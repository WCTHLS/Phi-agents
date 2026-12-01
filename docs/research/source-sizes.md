# Data source sizes

Measured by `scripts/measure_sources.py` on 2026-11-30 00:53 UTC. Nothing was downloaded in bulk: file sizes come from HEAD requests, counts from APIs or index files, and pages from a random sample of PDFs. Passages are estimated at 1.7 per page (the project's own corpus). Estimates from small samples are rough.

## Guidance documents (US FDA)

| Source | Items | Originals (MB) | Avg pages (sample) | Est. pages | Est. passages | Est. database (MB) | How measured | Note |
|---|---|---|---|---|---|---|---|---|
| FDA guidance documents | 1,004 CDER guidance documents | 297.7 | 18.3 (n=10) | 18,373 | 31,234 | 305.0 | FDA guidance index (all centres); PDF sizes as listed; page sample | 2788 guidances across all FDA centres; 1004 from CDER (drugs), 957 of them with a PDF link. Size is the sum of listed PDF sizes. |
| Orange Book | 1 file EOBZIP_2026_10.zip | 1.1 | — | — | — | — | bulk file size (HEAD, not downloaded) | Structured data: query as data, do not index as passages. |
| Orange Book (openFDA records) | 48,990 records | — | — | — | — | — | openFDA /drug/orangebook total | Structured data: query as data, do not index as passages. |
| Drugs@FDA | 1 file dafdata20261127.zip | 5.8 | — | — | — | — | bulk file size (HEAD, not downloaded) | Structured data: query as data, do not index as passages. Review PDFs inside Drugs@FDA are not counted. |
| Drugs@FDA (openFDA records) | 29,491 records | — | — | — | — | — | openFDA /drug/drugsfda total | Structured data: query as data, do not index as passages. |
| Inactive Ingredient Database | 1 file iig_october_2026.zip | 0.6 | — | — | — | — | bulk file size (HEAD, not downloaded) | Structured data: query as data, do not index as passages. The quarterly file link changes each quarter. |
| DMF list | 1 Excel file (3rd Quarter 2026) | 51.5 | — | — | — | — | bulk file size (HEAD, not downloaded) | Structured list: query as data, do not index as passages. |
| FDA product-specific guidances | not measured | — | — | — | — | — | — | accessdata.fda.gov: crawling only at night (robots.txt); export the listing to Excel by hand |
| Dissolution Methods Database | not measured | — | — | — | — | — | — | accessdata.fda.gov: crawling only at night (robots.txt); count the printable list by hand |

## Guidance documents (EMA)

| Source | Items | Originals (MB) | Avg pages (sample) | Est. pages | Est. passages | Est. database (MB) | How measured | Note |
|---|---|---|---|---|---|---|---|---|
| EMA scientific guidelines library | 751 human guideline pages | — | — | — | — | — | EMA JSON index (scientific guidelines) | 1001 guideline pages in total (human and veterinary). Each entry is a guideline page that may hold several PDFs (drafts, comments, final); pages not sampled. |
| EMA product-specific bioequivalence guidance | 99 guidance pages | — | — | — | — | — | EMA JSON index, titles containing 'product-specific bioequivalence' | Each entry is a guideline page that may hold several PDFs (drafts, comments, final); pages not sampled. |
| EMA medicines and EPARs | 20,442 EPAR documents | ~6,580.7 | 15.0 (n=10) | 306,630 | 521,271 | 5,090.5 | EMA JSON index (EPAR documents); page sample | All EPAR documents for all medicines (assessment reports, product information, variation reports). Size is the sample's average PDF size times the document count. |
| EMA medicines (records) | 2,765 medicine records | — | — | — | — | — | EMA JSON index (medicines) | Structured records: query as data, do not index as passages. |
| EC Union Register | not measured | — | — | — | — | — | — | JSON dataset is BETA and its download link is not confirmed; check by hand |

## ICH

| Source | Items | Originals (MB) | Avg pages (sample) | Est. pages | Est. passages | Est. database (MB) | How measured | Note |
|---|---|---|---|---|---|---|---|---|
| ICH guidelines (as republished by EMA) | 122 guideline pages | — | — | — | — | — | EMA JSON index, titles starting 'ICH' | Proxy: EMA republishes ICH guidelines. ich.org itself has no index file. |

## Patents

| Source | Items | Originals (MB) | Avg pages (sample) | Est. pages | Est. passages | Est. database (MB) | How measured | Note |
|---|---|---|---|---|---|---|---|---|
| USPTO Open Data Portal / PatentsView | not measured | — | — | — | — | — | — | needs a USPTO.gov account and API key; not set up |
| Google Patents Public Data (BigQuery) | not measured | — | — | — | — | — | — | needs a Google Cloud project; table sizes are free metadata once set up |
| EPO OPS | not measured | — | — | — | — | — | — | needs registration (OAuth key and secret); not set up |
| USPTO Patent Public Search, WIPO PATENTSCOPE, Google Patents web, European Patent Register | not measured | — | — | — | — | — | — | websites that must not be automated; use the data services above |

## Scientific literature

| Source | Items | Originals (MB) | Avg pages (sample) | Est. pages | Est. passages | Est. database (MB) | How measured | Note |
|---|---|---|---|---|---|---|---|---|
| PubMed | 41,516,859 citations (abstracts where available) | 51,773.5 | — | — | 41,516,859 | 405,438.1 | E-utilities count; baseline directory listing | Baseline: 1334 compressed XML files. Estimate: about one passage per record. Metadata only; showing full abstracts needs legal review. |
| SciFinder, ScienceDirect, AAPS journals | not measured | — | — | — | — | — | — | licensed; size comes with the licence (vendor figures only) |
| Handbook of Pharmaceutical Excipients, USP-NF, European Pharmacopoeia | not measured | — | — | — | — | — | — | licensed; no API or bulk export |

## Storage totals (measured sources only)

Originals are the files we would keep (PDFs, data files, compressed PubMed XML). Database is the space for indexed passages at about 10 KB each. Structured data files (Orange Book, Drugs@FDA, IID, DMF list) count as originals only, since they would be queried as data rather than indexed. Sources marked not measured are not included, and neither are EMA guideline pages, whose PDFs were not sampled.

| Scope | Originals | Database | Total |
|---|---|---|---|
| Regulatory sources measured (FDA, EMA) | 6.8 GB | 5.3 GB | 12.0 GB |
| Including PubMed metadata | 57.3 GB | 401.2 GB | 458.5 GB |
