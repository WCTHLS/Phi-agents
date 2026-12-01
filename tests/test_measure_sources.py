"""Tests for the pure parts of scripts/measure_sources.py (no network)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "measure_sources.py"
_spec = importlib.util.spec_from_file_location("measure_sources", _PATH)
ms = importlib.util.module_from_spec(_spec)
sys.modules["measure_sources"] = ms
_spec.loader.exec_module(ms)


@pytest.mark.parametrize(
    ("text", "megabytes"),
    [
        ('<a href="/media/1/download">PDF (137.72 KB)</a>', 137.72 / 1024),
        ("PDF (2.5 MB)", 2.5),
        ("PDF (1 GB)", 1024.0),
        ("no size here", None),
        ("", None),
    ],
)
def test_the_size_written_in_a_link_is_read_in_megabytes(text, megabytes) -> None:
    found = ms.size_in_link(text)
    if megabytes is None:
        assert found is None
    else:
        assert found == pytest.approx(megabytes)


def test_pages_and_passages_scale_with_the_sample_average() -> None:
    assert ms.estimate(100, 20.0) == (2000, round(2000 * ms.PASSAGES_PER_PAGE))
    assert ms.estimate(100, None) == (None, None)


def test_a_directory_listing_gives_each_compressed_xml_file_and_its_size() -> None:
    html = (
        '<a href="pubmed26n0001.xml.gz">pubmed26n0001.xml.gz</a>   2026-01-01 10:00   27M\n'
        '<a href="pubmed26n0002.xml.gz">pubmed26n0002.xml.gz</a>   2026-01-01 10:01   512K\n'
        '<a href="pubmed26n0001.xml.gz.md5">pubmed26n0001.xml.gz.md5</a> 2026-01-01 10:00 60\n'
    )
    files = ms.parse_listing(html)
    assert [name for name, _ in files] == ["pubmed26n0001.xml.gz", "pubmed26n0002.xml.gz"]
    assert files[0][1] == pytest.approx(27.0) and files[1][1] == pytest.approx(0.5)


def test_the_script_never_requests_accessdata_fda_gov() -> None:
    with pytest.raises(RuntimeError, match="not crawled"):
        ms.Polite(delay_scale=0).get("https://www.accessdata.fda.gov/scripts/cder/psg/index.cfm")


def test_every_source_on_the_slide_is_measured_or_listed_with_a_reason(capsys) -> None:
    assert ms.main(["--dry-run"]) == 0
    printed = capsys.readouterr().out
    for name in (
        "FDA guidance documents",
        "Orange Book",
        "Drugs@FDA",
        "Inactive Ingredient Database",
        "DMF list",
        "EMA",
        "PubMed",
        "product-specific guidances",
        "Dissolution Methods",
        "EC Union Register",
        "PatentsView",
        "BigQuery",
        "EPO OPS",
        "WIPO",
        "SciFinder",
        "ScienceDirect",
        "AAPS",
        "Excipients",
        "USP-NF",
        "European Pharmacopoeia",
    ):
        assert name in printed, name


def test_database_space_is_ten_kilobytes_per_passage() -> None:
    assert ms.db_megabytes(1024) == pytest.approx(10.0)
    assert ms.db_megabytes(None) is None


def test_storage_totals_add_originals_and_database_and_leave_out_unmeasured_sources() -> None:
    rows = [
        ms.Measurement("g", "FDA guidance documents", True, megabytes=1024.0, est_db_mb=2048.0),
        ms.Measurement("g", "PubMed", True, megabytes=0.0, est_db_mb=10240.0),
        ms.Measurement("g", "SciFinder", False, megabytes=99999.0),
    ]
    text = "\n".join(ms.totals(rows))
    assert "| Regulatory sources measured (FDA, EMA) | 1.0 GB | 2.0 GB | 3.0 GB |" in text
    assert "| Including PubMed metadata | 1.0 GB | 12.0 GB | 13.0 GB |" in text
