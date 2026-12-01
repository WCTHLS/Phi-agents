#!/usr/bin/env python3
"""Measure how big each data source on the SME's list is, without downloading the datasets.

Plain language: before deciding what to ingest we need a rough size for every source: how many
documents or records, how many megabytes, and roughly how many pages and passages that would make.
This script asks each free source cheaply: the size of a bulk file (a HEAD request, nothing is
downloaded), a record count from an API, or the source's own index file. For PDF sources it opens
a small random sample of documents to count their pages and scales that up.

Sources that need an API key (USPTO Open Data Portal, EPO OPS, Google BigQuery), licensed sources
(SciFinder, ScienceDirect, compendia) and web pages we may not crawl (see
docs/research/data-source-licences-and-access.md) are listed with the reason they were not measured.

Politeness: one request at a time, a pause between requests to the same site (30 s for fda.gov,
as its robots.txt asks), a clear User-Agent, and nothing from accessdata.fda.gov (its robots.txt
allows crawling only at night, US Eastern time). Nothing is written to the database. No model
tokens are used.

Usage (from the repository root):
    python scripts/measure_sources.py --dry-run          # list what would be asked, ask nothing
    python scripts/measure_sources.py                     # about 15 minutes with the default sample
    python scripts/measure_sources.py --sample 3          # quicker, rougher page estimates
    python scripts/measure_sources.py --out docs/research/source-sizes
Writes <out>.md and <out>.csv (default docs/research/source-sizes).
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import random
import re
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urljoin, urlparse

USER_AGENT = "pharma-ai-source-measure/0.1 (internal research; contact: project team)"
# Measured on the project's own corpus: 661 passages from about 390 pages.
PASSAGES_PER_PAGE = 1.7
# Database space per passage: its text, the 384-number vector, the vector index and the keyword
# index. About 10 KB on the project's own database (a planning figure, not a measurement per source).
DB_KB_PER_PASSAGE = 10
# Pause between two requests to the same host, in seconds.
HOST_DELAY = {"www.fda.gov": 30.0, "api.fda.gov": 1.0, "www.ema.europa.eu": 5.0}
DEFAULT_DELAY = 2.0
TIMEOUT = 120

FDA_GUIDANCE_INDEX = "https://www.fda.gov/files/api/datatables/static/search-for-guidance.json"
EMA_REPORTS = "https://www.ema.europa.eu/en/documents/report/"
PUBMED_COUNT = (
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    "?db=pubmed&term=all%5Bsb%5D&rettype=count&retmode=json"
)
PUBMED_BASELINE = "https://ftp.ncbi.nlm.nih.gov/pubmed/baseline/"


@dataclass
class Measurement:
    group: str  # the category on the SME's slide
    source: str
    measured: bool
    method: str = ""
    items: int | None = None  # documents or records
    item_kind: str = ""  # what an item is: PDF documents, records, files
    megabytes: float | None = None  # size of the originals we would keep
    size_estimated: bool = False  # True: average sample size x item count, not a stated size
    avg_pages: float | None = None  # from the sample
    est_pages: int | None = None
    est_passages: int | None = None
    est_db_mb: float | None = None  # database space for the passages
    note: str = ""
    sample_size: int = 0
    measured_at: str = field(
        default_factory=lambda: datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    )


# --- pure helpers (tested in tests/test_measure_sources.py) --------------------------------------


_SIZE = re.compile(r"\((\d+(?:\.\d+)?)\s*(KB|MB|GB)\)", re.IGNORECASE)
_UNIT = {"KB": 1 / 1024, "MB": 1.0, "GB": 1024.0}


def size_in_link(text: str) -> float | None:
    """'PDF (137.72 KB)' -> 0.134 (megabytes). None if no size is written."""
    match = _SIZE.search(text or "")
    if not match:
        return None
    return float(match.group(1)) * _UNIT[match.group(2).upper()]


def db_megabytes(passages: int | None) -> float | None:
    """Database space for ``passages`` passages, in megabytes."""
    return None if passages is None else round(passages * DB_KB_PER_PASSAGE / 1024, 1)


def estimate(items: int, avg_pages: float | None) -> tuple[int | None, int | None]:
    """(pages, passages) for ``items`` documents of ``avg_pages`` pages each."""
    if avg_pages is None:
        return None, None
    pages = round(items * avg_pages)
    return pages, round(pages * PASSAGES_PER_PAGE)


_LISTING = re.compile(
    r'href="([^"]+\.xml\.gz)".*?(\d{4}-\d{2}-\d{2} \d{2}:\d{2})\s+(\d+(?:\.\d+)?)([KMG]?)',
    re.IGNORECASE,
)


def parse_listing(html: str) -> list[tuple[str, float]]:
    """(file name, megabytes) for each .xml.gz file in an Apache-style directory listing."""
    files = []
    for name, _date, number, unit in _LISTING.findall(html):
        scale = {"": 1 / 1024**2, "K": 1 / 1024, "M": 1.0, "G": 1024.0}[unit.upper()]
        files.append((name, float(number) * scale))
    return files


def strip_tags(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text or "").strip()


# --- polite HTTP ----------------------------------------------------------------------------------


class Polite:
    """One request at a time, with a pause per host. Raises nothing: returns None on failure."""

    def __init__(self, delay_scale: float = 1.0) -> None:
        self._last: dict[str, float] = {}
        self._scale = delay_scale
        self.requests = 0

    def _wait(self, url: str) -> None:
        host = urlparse(url).netloc
        if "accessdata.fda.gov" in host:
            raise RuntimeError(
                "accessdata.fda.gov is not crawled by this script (robots.txt hours)"
            )
        gap = HOST_DELAY.get(host, DEFAULT_DELAY) * self._scale
        since = time.monotonic() - self._last.get(host, -1e9)
        if since < gap:
            time.sleep(gap - since)
        self._last[host] = time.monotonic()

    def get(self, url: str, method: str = "GET") -> tuple[bytes, dict[str, str]] | None:
        self._wait(url)
        request = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
        self.requests += 1
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                return response.read(), {k.lower(): v for k, v in response.headers.items()}
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            print(f"    request failed: {url} ({exc})")
            return None

    def json(self, url: str):
        got = self.get(url)
        return json.loads(got[0].decode("utf-8")) if got else None


def pdf_pages(data: bytes) -> int | None:
    try:
        from pypdf import PdfReader

        return len(PdfReader(io.BytesIO(data)).pages)
    except Exception:  # noqa: BLE001 - a damaged or unusual PDF just leaves the sample smaller
        return None


def sample_pages(
    http: Polite, urls: list[str], n: int, seed: int = 7
) -> tuple[float | None, int, float | None]:
    """(average pages, PDFs read, average megabytes) over a random sample of PDFs."""
    chosen = random.Random(seed).sample(urls, min(n, len(urls)))
    counts, sizes = [], []
    for url in chosen:
        got = http.get(url)
        pages = pdf_pages(got[0]) if got else None
        if pages:
            counts.append(pages)
            sizes.append(len(got[0]) / 1024**2)
            print(f"    sampled {pages:>4} pages {sizes[-1]:6.2f} MB  {url[:80]}")
    if not counts:
        return None, 0, None
    return sum(counts) / len(counts), len(counts), sum(sizes) / len(sizes)


# --- measurements ---------------------------------------------------------------------------------


def bulk_file(group: str, source: str, url: str, note: str) -> Callable[[Polite, int], Measurement]:
    def run(http: Polite, _sample: int) -> Measurement:
        got = http.get(url, method="HEAD")
        if not got:
            return Measurement(group, source, False, note=f"HEAD request failed: {url}")
        size = int(got[1].get("content-length", 0)) / 1024**2
        name = got[1].get("content-disposition", "").split("filename=")[-1] or url
        return Measurement(
            group,
            source,
            True,
            "bulk file size (HEAD, not downloaded)",
            1,
            f"file {name}",
            round(size, 2),
            note=note,
        )

    return run


def openfda_total(group: str, source: str, endpoint: str, note: str):
    def run(http: Polite, _sample: int) -> Measurement:
        data = http.json(f"https://api.fda.gov/drug/{endpoint}.json?limit=1")
        total = data["meta"]["results"]["total"] if data else None
        return Measurement(
            group,
            source,
            total is not None,
            f"openFDA /drug/{endpoint} total",
            total,
            "records",
            note=note,
        )

    return run


def dmf_list(http: Polite, _sample: int) -> Measurement:
    group, source = "Guidance documents (US FDA)", "DMF list"
    page = http.get("https://www.fda.gov/drugs/drug-master-files-dmfs/list-drug-master-files-dmfs")
    match = (
        re.search(
            r'href="(/media/\d+/download[^"]*)"[^>]*>([^<]*)</a>\s*\(XLS[^)]*\)',
            page[0].decode("utf-8", "replace"),
        )
        if page
        else None
    )
    if not match:
        return Measurement(group, source, False, note="DMF download link not found on the FDA page")
    head = http.get(urljoin("https://www.fda.gov", match.group(1)), method="HEAD")
    size = int(head[1].get("content-length", 0)) / 1024**2 if head else None
    return Measurement(
        group,
        source,
        head is not None,
        "bulk file size (HEAD, not downloaded)",
        1,
        f"Excel file ({match.group(2).strip()})",
        round(size, 2) if size else None,
        note="Structured list: query as data, do not index as passages.",
    )


def fda_guidance(http: Polite, sample: int) -> Measurement:
    group, source = "Guidance documents (US FDA)", "FDA guidance documents"
    rows = http.json(FDA_GUIDANCE_INDEX)
    if not rows:
        return Measurement(group, source, False, note="guidance index not reachable")
    cder = [r for r in rows if "Drug Evaluation" in r.get("field_center", "")]
    links = [r.get("field_associated_media_2", "") for r in cder]
    sizes = [s for s in (size_in_link(link) for link in links) if s]
    urls = [
        urljoin("https://www.fda.gov", m.group(1))
        for link in links
        if (m := re.search(r'href="(/media/\d+/download)"', link))
    ]
    avg, n, _avg_mb = sample_pages(http, urls, sample)
    pages, passages = estimate(len(cder), avg)
    return Measurement(
        group,
        source,
        True,
        "FDA guidance index (all centres); PDF sizes as listed; page sample",
        items=len(cder),
        item_kind="CDER guidance documents",
        megabytes=round(sum(sizes), 1),
        avg_pages=round(avg, 1) if avg else None,
        est_pages=pages,
        est_passages=passages,
        est_db_mb=db_megabytes(passages),
        note=(
            f"{len(rows)} guidances across all FDA centres; {len(cder)} from CDER (drugs), "
            f"{len(urls)} of them with a PDF link. Size is the sum of listed PDF sizes."
        ),
        sample_size=n,
    )


def ema_reports(http: Polite, sample: int) -> list[Measurement]:
    out = []
    guides = http.json(EMA_REPORTS + "scientific-guidelines-output-json-report_en.json")
    if guides:
        rows = guides["data"]
        human = [r for r in rows if "Human" in r["category"]]
        psbe = [r for r in rows if "product-specific bioequivalence" in r["title"].lower()]
        ich = [r for r in rows if r["title"].upper().startswith("ICH ")]
        note = (
            "Each entry is a guideline page that may hold several PDFs (drafts, comments, final); "
            "pages not sampled."
        )
        out += [
            Measurement(
                "Guidance documents (EMA)",
                "EMA scientific guidelines library",
                True,
                "EMA JSON index (scientific guidelines)",
                len(human),
                "human guideline pages",
                note=f"{len(rows)} guideline pages in total (human and veterinary). {note}",
            ),
            Measurement(
                "Guidance documents (EMA)",
                "EMA product-specific bioequivalence guidance",
                True,
                "EMA JSON index, titles containing 'product-specific bioequivalence'",
                len(psbe),
                "guidance pages",
                note=note,
            ),
            Measurement(
                "ICH",
                "ICH guidelines (as republished by EMA)",
                True,
                "EMA JSON index, titles starting 'ICH'",
                len(ich),
                "guideline pages",
                note="Proxy: EMA republishes ICH guidelines. ich.org itself has no index file.",
            ),
        ]
    epars = http.json(EMA_REPORTS + "documents-output-epar_documents_json-report_en.json")
    if epars:
        rows = epars["data"]
        urls = [r["document_url"] for r in rows if r.get("document_url", "").endswith(".pdf")]
        avg, n, avg_mb = sample_pages(http, urls, sample)
        pages, passages = estimate(len(rows), avg)
        out.append(
            Measurement(
                "Guidance documents (EMA)",
                "EMA medicines and EPARs",
                True,
                "EMA JSON index (EPAR documents); page sample",
                len(rows),
                "EPAR documents",
                megabytes=round(avg_mb * len(rows), 1) if avg_mb else None,
                size_estimated=True,
                avg_pages=round(avg, 1) if avg else None,
                est_pages=pages,
                est_passages=passages,
                est_db_mb=db_megabytes(passages),
                note="All EPAR documents for all medicines (assessment reports, product information, "
                "variation reports). Size is the sample's average PDF size times the document count.",
                sample_size=n,
            )
        )
    medicines = http.json(EMA_REPORTS + "medicines-output-medicines_json-report_en.json")
    if medicines:
        out.append(
            Measurement(
                "Guidance documents (EMA)",
                "EMA medicines (records)",
                True,
                "EMA JSON index (medicines)",
                len(medicines["data"]),
                "medicine records",
                note="Structured records: query as data, do not index as passages.",
            )
        )
    return out


def pubmed(http: Polite, _sample: int) -> Measurement:
    group, source = "Scientific literature", "PubMed"
    count = http.json(PUBMED_COUNT)
    total = int(count["esearchresult"]["count"]) if count else None
    listing = http.get(PUBMED_BASELINE)
    files = parse_listing(listing[0].decode("utf-8", "replace")) if listing else []
    return Measurement(
        group,
        source,
        total is not None,
        "E-utilities count; baseline directory listing",
        total,
        "citations (abstracts where available)",
        round(sum(mb for _, mb in files), 1) if files else None,
        est_passages=total,
        est_db_mb=db_megabytes(total),
        note=(
            f"Baseline: {len(files)} compressed XML files. Estimate: about one passage per record. "
            "Metadata only; showing full abstracts needs legal review."
        ),
    )


NOT_MEASURED = [
    (
        "Guidance documents (US FDA)",
        "FDA product-specific guidances",
        "accessdata.fda.gov: crawling only at night (robots.txt); export the listing to Excel by hand",
    ),
    (
        "Guidance documents (US FDA)",
        "Dissolution Methods Database",
        "accessdata.fda.gov: crawling only at night (robots.txt); count the printable list by hand",
    ),
    (
        "Guidance documents (EMA)",
        "EC Union Register",
        "JSON dataset is BETA and its download link is not confirmed; check by hand",
    ),
    (
        "Patents",
        "USPTO Open Data Portal / PatentsView",
        "needs a USPTO.gov account and API key; not set up",
    ),
    (
        "Patents",
        "Google Patents Public Data (BigQuery)",
        "needs a Google Cloud project; table sizes are free metadata once set up",
    ),
    ("Patents", "EPO OPS", "needs registration (OAuth key and secret); not set up"),
    (
        "Patents",
        "USPTO Patent Public Search, WIPO PATENTSCOPE, Google Patents web, European Patent Register",
        "websites that must not be automated; use the data services above",
    ),
    (
        "Scientific literature",
        "SciFinder, ScienceDirect, AAPS journals",
        "licensed; size comes with the licence (vendor figures only)",
    ),
    (
        "Scientific literature",
        "Handbook of Pharmaceutical Excipients, USP-NF, European Pharmacopoeia",
        "licensed; no API or bulk export",
    ),
]


def plan() -> list[tuple[str, Callable[[Polite, int], Measurement | list[Measurement]]]]:
    fda = "Guidance documents (US FDA)"
    data_note = "Structured data: query as data, do not index as passages."
    return [
        ("FDA guidance documents", fda_guidance),
        (
            "Orange Book (file)",
            bulk_file(
                fda, "Orange Book", "https://www.fda.gov/media/76860/download?attachment", data_note
            ),
        ),
        (
            "Orange Book (records)",
            openfda_total(fda, "Orange Book (openFDA records)", "orangebook", data_note),
        ),
        (
            "Drugs@FDA (file)",
            bulk_file(
                fda,
                "Drugs@FDA",
                "https://www.fda.gov/media/89850/download?attachment",
                data_note + " Review PDFs inside Drugs@FDA are not counted.",
            ),
        ),
        (
            "Drugs@FDA (records)",
            openfda_total(fda, "Drugs@FDA (openFDA records)", "drugsfda", data_note),
        ),
        (
            "Inactive Ingredient Database",
            bulk_file(
                fda,
                "Inactive Ingredient Database",
                "https://www.fda.gov/media/195788/download?attachment",
                data_note + " The quarterly file link changes each quarter.",
            ),
        ),
        ("DMF list", dmf_list),
        ("EMA (guidelines, product-specific BE, ICH, EPARs, medicines)", ema_reports),
        ("PubMed", pubmed),
    ]


# --- output ---------------------------------------------------------------------------------------


def fmt(value) -> str:
    if value is None:
        return "—"
    if isinstance(value, float):
        return f"{value:,.1f}"
    if isinstance(value, int):
        return f"{value:,}"
    return str(value)


def write(results: list[Measurement], out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out.with_suffix(".csv"), "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(asdict(results[0]).keys()))
        writer.writeheader()
        for r in results:
            writer.writerow(asdict(r))
    lines = [
        "# Data source sizes",
        "",
        (
            f"Measured by `scripts/measure_sources.py` on {results[0].measured_at}. Nothing was downloaded "
            "in bulk: file sizes come from HEAD requests, counts from APIs or index files, and pages from a "
            f"random sample of PDFs. Passages are estimated at {PASSAGES_PER_PAGE} per page (the project's own "
            "corpus). Estimates from small samples are rough."
        ),
        "",
    ]
    for group in dict.fromkeys(r.group for r in results):
        lines += [
            f"## {group}",
            "",
            (
                "| Source | Items | Originals (MB) | Avg pages (sample) | Est. pages | Est. passages "
                "| Est. database (MB) | How measured | Note |"
            ),
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for r in (r for r in results if r.group == group):
            if r.measured:
                items = f"{fmt(r.items)} {r.item_kind}".strip()
                avg = f"{fmt(r.avg_pages)} (n={r.sample_size})" if r.avg_pages else "—"
                size = (
                    f"~{fmt(r.megabytes)}" if r.size_estimated and r.megabytes else fmt(r.megabytes)
                )
                lines.append(
                    f"| {r.source} | {items} | {size} | {avg} | {fmt(r.est_pages)} | "
                    f"{fmt(r.est_passages)} | {fmt(r.est_db_mb)} | {r.method} | {r.note} |"
                )
            else:
                lines.append(f"| {r.source} | not measured | — | — | — | — | — | — | {r.note} |")
        lines.append("")
    lines += totals(results)
    out.with_suffix(".md").write_text("\n".join(lines), encoding="utf-8")


def totals(results: list[Measurement]) -> list[str]:
    """Storage totals for what was measured, with and without PubMed (it dwarfs the rest)."""
    measured = [r for r in results if r.measured]

    def row(label: str, rows: list[Measurement]) -> str:
        originals = sum(r.megabytes or 0 for r in rows)
        db = sum(r.est_db_mb or 0 for r in rows)
        return (
            f"| {label} | {originals / 1024:,.1f} GB | {db / 1024:,.1f} GB | "
            f"{(originals + db) / 1024:,.1f} GB |"
        )

    regulatory = [r for r in measured if r.source != "PubMed"]
    return [
        "## Storage totals (measured sources only)",
        "",
        (
            "Originals are the files we would keep (PDFs, data files, compressed PubMed XML). Database is "
            f"the space for indexed passages at about {DB_KB_PER_PASSAGE} KB each. Structured data files "
            "(Orange Book, Drugs@FDA, IID, DMF list) count as originals only, since they would be queried "
            "as data rather than indexed. Sources marked not measured are not included, and neither are "
            "EMA guideline pages, whose PDFs were not sampled."
        ),
        "",
        "| Scope | Originals | Database | Total |",
        "|---|---|---|---|",
        row("Regulatory sources measured (FDA, EMA)", regulatory),
        row("Including PubMed metadata", measured),
        "",
    ]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument(
        "--sample", type=int, default=10, help="PDFs to open per source for page counts"
    )
    ap.add_argument("--out", type=Path, default=Path("docs/research/source-sizes"))
    ap.add_argument("--dry-run", action="store_true", help="list what would be asked, ask nothing")
    args = ap.parse_args(argv)

    steps = plan()
    if args.dry_run:
        print("Would measure:")
        for name, _ in steps:
            print(f"  - {name}")
        print("Would list as not measured:")
        for group, source, reason in NOT_MEASURED:
            print(f"  - [{group}] {source}: {reason}")
        return 0

    http = Polite()
    started = time.monotonic()
    results: list[Measurement] = []
    for name, step in steps:
        print(f"measuring {name} ...")
        got = step(http, args.sample)
        results += got if isinstance(got, list) else [got]
    results += [Measurement(g, s, False, note=reason) for g, s, reason in NOT_MEASURED]
    order = [
        "Guidance documents (US FDA)",
        "Guidance documents (EMA)",
        "ICH",
        "Patents",
        "Scientific literature",
    ]
    results.sort(key=lambda r: order.index(r.group))
    write(results, args.out)
    print(
        f"\n{http.requests} requests in {time.monotonic() - started:.0f} s. "
        f"Wrote {args.out.with_suffix('.md')} and {args.out.with_suffix('.csv')}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
