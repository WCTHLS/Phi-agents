# Data Source Licensing and Access Register

| Item | Detail |
|---|---|
| Document | Data source licensing and access register |
| Version | 1.0 |
| Date | 30 November 2026 |
| Status | Draft for team review |
| Scope | The 26 literature, regulatory, patent and reference sources identified for generic tablet (ANDA) development research |
| Use case assessed | Automated retrieval, storage of versioned copies, indexing in an internal AI search system, and display of verbatim quotes with citations to users inside a client organisation |
| Important | The verdicts are a technical reading of published terms. They are not legal advice and require legal review before production use. |

## 1. Executive summary

- **Regulator and government sources are usable.** FDA, EMA, the EC Union Register, ICH, the USPTO Open Data Portal, PatentsView, the Google Patents BigQuery dataset and EPO OPS can be retrieved automatically, stored, indexed and quoted verbatim at no or low cost, provided each source's attribution rule and rate limits are followed.
- **Commercial content cannot be ingested under a standard subscription.** SciFinder, ScienceDirect, paywalled AAPS journal articles, the Handbook of Pharmaceutical Excipients, USP-NF and the European Pharmacopoeia all restrict text and data mining, AI use or multi-user display. Each requires a written licence.
- **Four patent websites must not be automated.** USPTO Patent Public Search, the Google Patents website, the PATENTSCOPE web interface and the European Patent Register website prohibit or do not support automated access. The same data is available through sanctioned APIs and bulk files.
- **PubMed sits in between.** Its metadata is free for commercial use, but publishers, not the U.S. National Library of Medicine, own the copyright in many abstracts, so displaying full abstracts needs legal review.
- **Five older ICH guidelines carry no reuse notice.** Q8(R2), Q10, Q6A, Q3A(R2) and Q3B(R2) contain no copyright or legal notice. Their reuse terms should be confirmed with the ICH Secretariat.
- **The regulatory core is a manageable size.** FDA drug guidance and EMA assessment documents together come to about 12 GB, including the search database. PubMed would need about 460 GB and is better searched live.

**Practical consequence.** A first release can cover the regulatory and patent core of generic tablet research. Excipient, compendial and full-text literature content needs negotiated licences; until those are signed, it should be handled as citation-only, without storing or displaying licensed text.

## 2. Scope and method

### 2.1 Sources reviewed

The register covers every source on the list under review, grouped in five categories: US FDA guidance and databases, EMA guidance and registers, ICH guidelines, patents, and scientific literature (which also includes the pharmacopoeias and the excipients handbook). For each website that must not be automated, the sanctioned data service that replaces it is listed alongside and marked *(channel)*.

### 2.2 Method

Each source's published terms of use, licence notices, API documentation and price lists were reviewed on 29 and 30 November 2026. Where a page could not be read, the item is marked **UNVERIFIED**. Data volumes were measured with lightweight requests (file headers, record counts and small document samples) rather than full downloads.

### 2.3 Verdict definitions

| Verdict | Meaning |
|---|---|
| Usable now | The terms allow the full use case; only standard attribution and rate-limit rules apply. |
| Usable with conditions | Allowed, but with specific constraints such as crawl limits, labelling, registration, fees, stale data or third-party exclusions. |
| Needs licence / legal review | The use case is not permitted, or not clearly permitted, without a written agreement. |

## 3. Register

### 3.1 Guidance documents (US FDA)

| Source | Commercial use (retrieve, store, index, quote) | Attribution | Access / API | Formats | Cost | Verdict |
|---|---|---|---|---|---|---|
| FDA guidance documents | Public domain; free reuse | Appreciated, not required; FDA recommends recording the copy date and linking to the source | Web search page, no bulk export; 30 s between requests | PDF | Free | Usable with conditions (slow crawl; check each document for third-party content) |
| Orange Book | Public domain | As above | Bulk ZIP, updated monthly; openFDA `api.fda.gov` | Tilde-delimited text; JSON | Free | Usable now |
| Drugs@FDA | Public domain; openFDA data CC0 | As above | Bulk ZIP updated each weekday; openFDA `/drug/drugsfda.json` | Tab-delimited text (12 tables); JSON; PDF | Free | Usable now (check applicant-supplied documents for third-party content) |
| FDA product-specific guidances | Public domain | As above | Search page; listing export to Excel, CSV or PDF; crawl 11 pm–5 am US Eastern only | PDF | Free | Usable with conditions (night-time slow crawl) |
| Inactive Ingredient Database | Public domain | As above | Quarterly ZIP downloads | CSV text, Excel | Free | Usable now |
| Dissolution Methods Database | Public domain | As above | Web search only, no bulk file; crawl 11 pm–5 am US Eastern only | HTML | Free | Usable with conditions (night-time slow crawl; last updated 2019) |
| Drug Master File list | Public domain | As above | Quarterly Excel download (about 51.5 MB) | XLS | Free | Usable now |

### 3.2 Guidance documents (EMA)

| Source | Commercial use (retrieve, store, index, quote) | Attribution | Access / API | Formats | Cost | Verdict |
|---|---|---|---|---|---|---|
| EMA guidance documents and scientific guidelines library | Reproduction in part or in whole, in any format, permitted; third-party content excluded | **Required in every copy:** EMA, URL, month and year accessed | JSON index of the whole website (refreshed twice daily); PDFs; requests are throttled | JSON, PDF | Free | Usable now (with attribution) |
| EMA medicines and EPARs | As above; sponsor-supplied material in EPARs excluded | As above | JSON and nightly XLSX tables; PDFs | JSON, XLSX, PDF | Free | Usable now (flag third-party content) |
| EMA product-specific bioequivalence guidance | As above | As above | 99 entries in the scientific-guidelines JSON index | PDF | Free | Usable now |
| EC Union Register of medicinal products | CC BY 4.0 | Required: credit the source and indicate changes | HTML listings, RSS, JSON dataset (16.9 MB, 6,514 products); no API | HTML, JSON; decision and annex format **UNVERIFIED** | Free | Usable now |

### 3.3 ICH guidelines

| Source | Commercial use (retrieve, store, index, quote) | Attribution | Access / API | Formats | Cost | Verdict |
|---|---|---|---|---|---|---|
| ICH guidelines: Q1, Q3A(R2), Q3B(R2), Q3C, Q3D, Q6A, Q8(R2), Q9(R1), Q10, M7(R2) and the multidisciplinary guidelines | Public-licence notice in Q1 (2026), Q3C(R9), Q3D(R2), Q9(R1), M7(R2), M9 and M13A; **no notice** in Q8(R2), Q10, Q6A, Q3A(R2) and Q3B(R2) | Acknowledge ICH copyright; label any modification; no implied endorsement; no logo | PDFs on database.ich.org; no feed; website terms **UNVERIFIED** | PDF | Free | Usable with conditions (confirm the five older guidelines with the ICH Secretariat) |

### 3.4 Patents

| Source | Commercial use (retrieve, store, index, quote) | Attribution | Access / API | Formats | Cost | Verdict |
|---|---|---|---|---|---|---|
| USPTO Patent Public Search | Web interface not intended for bulk or automated use | n/a | Web only | HTML, PDF | Free | Do not automate; use the Open Data Portal |
| USPTO Open Data Portal *(channel)* | Public domain | Not required (recommended) | `https://api.uspto.gov/api/v1` with `x-api-key`; USPTO.gov account with profile details required for API and bulk files; 5 million metadata and 1.2 million document calls a week; 4–15 requests/s; no parallel requests | JSON (API); bulk formats **UNVERIFIED** | Free | Usable with account and key (organisation account requested) |
| PatentsView *(channel)* | CC BY 4.0 | Required: USPTO, PatentsView and access date | Part of the Open Data Portal; PatentSearch API with `X-Api-Key`, 45 requests/min; downloads need the same account | TSV/CSV tables; JSON | Free | Usable with account and key (with attribution) |
| WIPO PATENTSCOPE | Web terms prohibit automated queries; bulk data only through paid products | Per WIPO conditions | Web (at most 10 actions/min per IP); subscription web service; SFTP data products | XML, images | CHF 400–19,500 a year | Needs licence (derivative licence required to show data to client users) |
| Google Patents website | No sanctioned automated access; Google's terms are generally read as prohibiting automated queries | n/a | Web only | HTML | Free | Link-out only; use the BigQuery dataset for data |
| Google Patents Public Data (BigQuery) *(channel)* | CC BY 4.0 | Required: "Google Patents Public Data by IFI CLAIMS Patent Services and Google" | BigQuery project `patents-public-data`; Google Cloud account | SQL tables | First 1 TiB of queries a month free, then USD 6.25 per TiB | Usable now (control query cost) |
| European Patent Register website | Automated access not supported and may be blocked | n/a | Use OPS register services instead | HTML | Free | Do not automate; use EPO OPS |
| EPO Open Patent Services (OPS) *(channel)* | Licence allows use in own products and distribution as part of them, but not passing on the data as such; no royalties | No attribution clause; crediting the EPO is recommended | Registration; OAuth key and secret with short-lived token; about 10 searches/min and 1 request/s for family data | XML (JSON **UNVERIFIED**) | Free up to 4 GB a week; EUR 2,800 a year above | Usable with conditions |

### 3.5 Scientific literature and reference works

| Source | Commercial use (retrieve, store, index, quote) | Attribution | Access / API | Formats | Cost | Verdict |
|---|---|---|---|---|---|---|
| PubMed | Metadata free, including commercial use; abstracts owned by publishers | Required: "Courtesy of the U.S. National Library of Medicine"; no implied endorsement; currency statement | E-utilities (3 requests/s, 10 with a key); yearly baseline and daily update files | XML (some JSON) | Free | Usable now for metadata; legal review for full-abstract display |
| SciFinder (CAS) | AI, machine-learning and automated use restricted; separate data licence | Per licence | Web application only; no public API | Web; export formats **UNVERIFIED** | Quote-based | Needs licence |
| ScienceDirect (Elsevier) | Commercial text and data mining and AI use need a negotiated licence; crawlers prohibited | Per licence; CC BY open-access articles need attribution | `api.elsevier.com` with key and entitlement; quotas **UNVERIFIED** | XML, JSON, PDF, text | Subscription plus paid TDM licence | Needs licence (CC BY open-access articles usable) |
| Handbook of Pharmaceutical Excipients | Scraping, text and data mining, permanent storage and AI use explicitly prohibited | n/a | MedicinesComplete web service; no API | HTML | Quote-based | Needs licence |
| USP-NF | Copyrighted; per-user licence; no sharing or display without consent; AI clause **UNVERIFIED** | Per licence | online.uspnf.com; no API | HTML (DOI per document) | Per user | Needs licence |
| European Pharmacopoeia | Named, non-shareable seats; AI clause **UNVERIFIED** | Per licence | pheur.edqm.eu with EDQM login; no API | HTML; XLSX/CSV list exports | About GBP 550 / EUR 570 per licence a year | Needs licence |
| AAPS journals (Springer Nature) | Commercial text and data mining is paid; AI use and third-party access need an explicit licence | CC BY open-access articles: attribution | Springer Nature APIs, key as `api_key`; Open Access API free tier 500 calls/day, 100/min | JSON metadata; JATS XML full text for open access; PDF | Paid TDM licence; open access free | Needs licence (CC BY open-access articles usable) |

## 4. Source details

### 4.1 US FDA: seven public-domain sources

FDA states that, unless otherwise noted, its website text and graphics "are not copyrighted. They are in the public domain and may be republished, reprinted and otherwise used freely", and that credit "is appreciated but not required" ([FDA Website Policies](https://www.fda.gov/about-fda/about-website/website-policies)). FDA strongly recommends recording the date material was copied and linking to the source, which suits a design based on versioned copies and citations. openFDA data is licensed CC0 1.0, with commercial use allowed and no warranty ([openFDA Terms](https://open.fda.gov/terms/)). The only licence caveat is the "unless otherwise noted" exclusion: guidance documents can reproduce third-party figures, and Drugs@FDA holds applicant-submitted labels and reviews, so third-party material needs a check per document.

**Access rules.** Access is free and needs no login. The openFDA base URL is `https://api.fda.gov`, allowing 240 requests/min and 1,000 requests/day per IP without a key, or 120,000/day with a free key ([openFDA Authentication](https://open.fda.gov/apis/authentication/)). www.fda.gov asks for 30 seconds between requests ([fda.gov robots.txt](https://www.fda.gov/robots.txt)). accessdata.fda.gov, which hosts the product-specific guidance and dissolution databases, asks for 30 seconds between requests, crawling only between 11 pm and 5 am US Eastern time, and no more than two concurrent requests; the product-specific guidance and dissolution paths are not disallowed ([accessdata robots.txt](https://www.accessdata.fda.gov/robots.txt)).

**Guidance documents** are found through a filterable search page with email alerts but no export or bulk download ([FDA guidance search](https://www.fda.gov/regulatory-information/search-fda-guidance-documents)). Verdict: usable with conditions (slow crawl of PDFs, third-party check, copy date in citations).

**Orange Book** is a bulk ZIP of Products.txt, Patent.txt and Exclusivity.txt in tilde-delimited text, plus PDF appendices. It is updated monthly, generally around the end of the second week, covering the previous month's changes; the openFDA endpoint is also monthly ([Orange Book Data Files](https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files); [Orange Book Q&A guidance](https://www.fda.gov/media/160167/download)). Verdict: usable now.

**Drugs@FDA** is published as a ZIP of 12 tab-delimited tables, updated every weekday morning ([Drugs@FDA Data Files](https://www.fda.gov/drugs/drug-approvals-and-databases/drugsfda-data-files)), and as the openFDA endpoint `/drug/drugsfda.json` ([openFDA drug APIs](https://open.fda.gov/apis/drug/)). Verdict: usable now.

**Product-specific guidances** are searchable by active ingredient or reference product application number, with listing exports in Excel, CSV or PDF. The guidances themselves are PDFs, posted and revised on no fixed schedule ([FDA product-specific guidances](https://www.fda.gov/drugs/guidances-drugs/product-specific-guidances-generic-drug-development)). Verdict: usable with conditions (night-time slow crawl).

**Inactive Ingredient Database** is released quarterly (January, April, July and October) as zipped CSV and Excel files, with fields for ingredient, route, dosage form, CAS number, UNII and potency, and an archive back to 2009 ([IID Download](https://www.fda.gov/drugs/drug-approvals-and-databases/inactive-ingredients-database-download)). Verdict: usable now. It is the most valuable structured FDA file for tablet formulation.

**Dissolution Methods Database** offers only a web search and a printable list, and still shows "last updated February 8, 2019" despite planned quarterly updates ([Dissolution Methods Database](https://www.accessdata.fda.gov/scripts/cder/dissolution/index.cfm)). Verdict: usable with conditions. Crawl at night and slowly, show the last-updated date to users, and review the on-site disclaimer.

**Drug Master File list** is a quarterly Excel file of about 51.5 MB, currently "3rd Quarter 2026" ([List of DMFs](https://www.fda.gov/drugs/drug-master-files-dmfs/list-drug-master-files-dmfs)). Verdict: usable now.

### 4.2 EMA and the EC Union Register: free, with mandatory attribution

**EMA reuse terms.** EMA's legal notice allows content to "be reproduced and / or distributed, totally or in part, irrespective of the means and / or the formats used ... provided that EMA is always acknowledged as the source", and adds that "such acknowledgement must be included in each copy". Citations need no prior permission if the source is acknowledged. Third-party content, photographs not owned by EMA and the EMA logo are excluded, and EMA asks for the URL and the month and year of access ([EMA legal notice](https://www.ema.europa.eu/en/about-us/legal-notice)). Nothing excludes commercial use, although permission is inferred from the absence of a restriction rather than stated outright.

**EMA access.** EMA publishes its entire website in JSON format for automated use, refreshed twice daily at 06:00 and 18:00 Amsterdam time. The files cover all documents, EPAR documents, scientific guidelines and medicines, with titles, URLs, publication and update dates, and reference numbers ([EMA JSON data](https://www.ema.europa.eu/en/about-us/about-website/download-website-data-json-data-format)). XLSX medicine tables are refreshed overnight ([EMA medicine data](https://www.ema.europa.eu/en/medicines/download-medicine-data)). No rate limit is published, but EMA returns HTTP 429 (too many requests) after a short burst, so automated access needs backoff. Documents are PDFs.

**EMA verdicts.** Guidance documents and the scientific guidelines library: usable now, synchronised through the JSON index with PDFs fetched as they change. Medicines and EPARs: usable now, flagging sponsor-supplied figures and literature extracts as third-party material. Product-specific bioequivalence guidance: usable now on the same terms; the 99 guidances are listed in the scientific-guidelines index, and the update cadence is not stated ([EMA product-specific bioequivalence guidance](https://www.ema.europa.eu/en/human-regulatory-overview/research-development/scientific-guidelines/clinical-pharmacology-pharmacokinetics/product-specific-bioequivalence-guidance)).

**EC Union Register.** European Commission content is licensed under CC BY 4.0 through Decision 2011/833/EU, requiring that "appropriate credit is given and changes are indicated"; material not owned by the EU, and anything covered by patents, trade marks or logos, is excluded ([Commission legal notice](https://commission.europa.eu/legal-notice_en)). The register provides HTML listings of centrally authorised products, Commission decisions from the last six months, RSS feeds, and a JSON dataset of medicinal products (16.9 MB, 6,514 products: 2,659 human, 503 veterinary and 3,352 orphan designations; last updated 23 November 2026). The service is marked beta and has no API ([Union Register](https://ec.europa.eu/health/documents/community-register/html/index_en.htm)). The update frequency and the format of decision and annex documents are not confirmed, because product pages list documents through JavaScript. Verdict: usable now, credited as "© European Union, <year>; Union Register of medicinal products, CC BY 4.0".

### 4.3 ICH guidelines: copyright acknowledgement and change labelling

**Licence notice.** The legal notice printed in current ICH guideline PDFs allows the document to "be used, reproduced, incorporated into other works, adapted, modified, translated or distributed under a public license provided that ICH's copyright in the document is acknowledged at all times". Adaptations must be clearly labelled, any impression of ICH endorsement must be avoided, the ICH logo is excluded, and third-party content is excluded ([ICH E6(R3)](https://database.ich.org/sites/default/files/ICH%20E6%28R3%29_Step4_FinalConsolidatedGuideline_2026_0616_.pdf)). Copies hosted by PMDA carry the same wording ([PMDA copy](https://www.pmda.go.jp/files/000277728.pdf)), and EMA republishes ICH guidelines under its own terms ([EMA ICH guidelines](https://www.ema.europa.eu/en/human-regulatory/research-development/scientific-guidelines/ich-guidelines)), which offers a fallback route.

**Coverage of the notice.** The notice appears in Q1 (Step 4, 17 November 2026), Q3C(R9), Q3D(R2), Q9(R1), M9 and M13A, and in M7(R2) without the logo exception. **Q8(R2), Q10, Q6A, Q3A(R2) and Q3B(R2) carry no copyright or legal notice** (full text searched). The ich.org website terms, including any rule on automated retrieval, could not be retrieved.

**New Q1.** A consolidated Q1 stability guideline reached Step 4 on 17 November 2026, replacing the Q1A–Q1F series ([ICH Q1 (2026)](https://database.ich.org/sites/default/files/ICH_Q1_Step4_FinalGuideline_2026_1711.pdf)).

**Access.** ICH has no feed, so changes must be tracked from guideline pages and each PDF's document history table.

**Verdict:** usable with conditions. Cite as "© ICH, <code and version>, <URL>"; label AI-generated summaries as derived from ICH text and not endorsed by ICH; never show the logo. Verbatim quotes need no change label. Confirm the reuse terms of the five guidelines without a notice with the ICH Secretariat.

### 4.4 Patents: sanctioned APIs only

**USPTO Open Data Portal.** USPTO data is public domain and free. A data.gov record lists the portal's bulk datasets under the Public Domain Mark 1.0 ([data.gov](https://catalog-old.data.gov/dataset/open-data-portal-odp-bulk-datasets-api-search-product-data-and-download)), and API access costs nothing ([data.commerce.gov](https://data.commerce.gov/node/318560)). Since 18 June 2026 the portal requires a USPTO.gov account ([USPTO notice](https://www.uspto.gov/subscription-center/2026/uspto-open-data-portal-require-registration-access-beginning-june-18-2026)). **Correction (2 December 2026):** bulk products also need the key; the bulk dataset API returned "Unauthorized" without one, the old `bulkdata.uspto.gov` host no longer resolves, and the old PatentsView download links return 403. Since 18 August 2026 the account also requires a job title, organisation type, organisation name and intended use before the portal can be used. The API base URL is `https://api.uspto.gov/api/v1` with an `x-api-key` header; weekly quotas are 5 million metadata calls and 1.2 million document calls, at 4–15 requests per second, with no parallel requests per key ([ODP rate limits](https://data.uspto.gov/apis/api-rate-limits)). Bulk file formats are not confirmed. Verdict: usable once an account and key are set up (an organisation account is being requested), treating third-party material embedded in patents (some drawings, cited literature) with care.

**USPTO Patent Public Search** ([Patent Public Search](https://ppubs.uspto.gov/pubwebapp/static/pages/faq.html)) should not be automated. Archived USPTO terms described the interactive databases as "not intended to be a source for bulk downloads" and warned that automated users could be blocked ([archived terms](https://webarchive.library.unt.edu/web/20080916081744/http://www.uspto.gov/main/termsofuse.htm)); whether that wording is current is not confirmed. Verdict: links for users only; all automation goes through the Open Data Portal.

**PatentsView** moved into the Open Data Portal on 20 March 2026 ([USPTO notice](https://www.uspto.gov/subscription-center/2026/patentsview-migrating-uspto-open-data-portal-march-20)). Its bulk tables, including claims and description text, are CC BY 4.0, and the suggested citation names the USPTO, "Data Download Tables", PatentsView and an access date ([PatentsView downloads](https://patentsview.org/download/data-download-tables)). The PatentSearch API requires an `X-Api-Key` header and allows 45 requests per minute ([PatentSearch API](https://search.patentsview.org/docs/docs/Search%20API/SearchAPIReference)). Since the move, the download page redirects to the Open Data Portal and the old download links return 403 (checked 2 December 2026), so the tables need the same account and key. Verdict: usable with an account and key, with attribution.

**WIPO PATENTSCOPE.** The Terms of Use (October 2025) prohibit automated queries and treat more than 10 search actions per minute per IP as excessive ([PATENTSCOPE Terms](https://www.wipo.int/en/web/patentscope/data/terms_patentscope)). Bulk PCT data is sold under WIPO's General Conditions; redistributing it requires a derivative licence, and the licensee must stop its own users from bulk-downloading the data as is ([WIPO General Conditions](https://www.wipo.int/en/web/patentscope/data/terms)). PCT full text costs CHF 3,900 a year (non-derivative) or CHF 19,500 a year (derivative), and PCT images CHF 600 a year, delivered by SFTP ([WIPO data products](https://www.wipo.int/en/web/patentscope/data/subscribe-pct-data-products-services)); these prices may be out of date. Verdict: needs licence. Most PCT family members also appear in USPTO, EPO and Google data, so the purchase may be avoidable.

**Google Patents.** The BigQuery public dataset is CC BY 4.0, attributed to IFI CLAIMS Patent Services and Google, and covers bibliographic data for more than 90 million publications from 17 countries plus US full text, in project `patents-public-data` ([Google Cloud](https://cloud.google.com/blog/topics/public-datasets/introducing-patents-public-dataset-on-bigquery)). The first 1 TiB of query processing each month is free, then USD 6.25 per TiB ([BigQuery pricing](https://cloud.google.com/bigquery/pricing)). Verdict: usable now, selecting columns and partitions carefully to control cost. The Google Patents website is not a sanctioned automated source; no Patents-specific terms were found, and Google's general terms are read as prohibiting automated queries ([Google help](https://support.google.com/faqs/answer/6391039)). It should be used only as a citation link for users.

**EPO Open Patent Services.** The OPS terms grant "a non-exclusive, non-transferable, worldwide licence"; users "may use and include these data in their own machine-readable databases, products and services ... and may distribute the data as part of these products", but may not make the data available to the public, or copy and distribute it, "as such"; and no royalties are due on products built with the data ([OPS terms](https://www.epo.org/en/service-support/ordering/ops-terms-and-conditions)). The terms contain no attribution clause; crediting the EPO is still recommended, and the EPO's separate raw-data licence does require credit ([EPO raw data terms](https://www.epo.org/en/service-support/ordering/raw-data-terms-and-conditions)). Registration is mandatory, and access uses OAuth with a consumer key and secret and a short-lived token ([EPO developer portal](https://developers.epo.org/)). Fair use means roughly 10 searches per minute per IP, about one request per second for family services and a 1 Mbit/s cap on automated bulk traffic ([EPO fair use charter](https://epo.org/en/service-support/ordering/fair-use)). OPS is free up to 4 GB a week, then EUR 2,800 a year ([EPO price list](https://www.epo.org/pricelist)). Verdict: usable with conditions; for full mirroring, the paid raw-data products are the appropriate channel.

**European Patent Register and Espacenet websites** do not support automated access and may block it; the EPO directs automated users to OPS ([EPO fair use charter](https://epo.org/en/service-support/ordering/fair-use)). Verdict: do not automate; obtain register data through OPS.

### 4.5 Scientific literature: free metadata, licensed full text

**PubMed** is free. The E-utilities API at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/` allows 3 requests per second per IP, or 10 with an API key ([NCBI API keys](https://ncbiinsights.ncbi.nlm.nih.gov/2017/11/02/new-api-keys-for-the-e-utilities)), and any series of more than 100 requests should run at weekends or between 9 pm and 5 am US Eastern time on weekdays ([NCBI policies](https://www.ncbi.nlm.nih.gov/home/about/policies/)). NLM publishes a yearly XML baseline plus daily update files ([PubMed Download](https://pubmed.ncbi.nlm.nih.gov/download/)). Its terms charge no fees but require "Courtesy of the U.S. National Library of Medicine" to be displayed clearly, forbid implying endorsement, and require redistributors to keep data current or state that it may not be ([NLM Terms](https://www.nlm.nih.gov/databases/download/terms_and_conditions.html)). However, "NLM does not hold copyright on the abstracts in PubMed": publishers have only granted NLM permission, and users must clear copyright themselves ([NLM Web Policies](https://www.nlm.nih.gov/web_policies.html)). Only the PMC Open Access subset carries reusable licences ([PMC FAQ](https://pmc.ncbi.nlm.nih.gov/about/faq)). Verdict: usable now for metadata, MeSH terms and links; displaying full abstracts verbatim needs legal review. Until then, show short excerpts with a PMID link and keep each record's copyright information.

**SciFinder (CAS)** is web-only, with no public API and quote-based pricing. CAS trial terms forbid use "for the purposes of machine learning ... or any other artificial intelligence purposes" ([CAS BioFinder terms](https://www.cas.org/solutions/biofinder/legal)). The licence agreement defers to an Information Use Policy that CAS can change ([CAS EULA](https://brandcdn.cas.org/G2HB3KG8/as/4cpbcbp548nxghvfgtj2fx/EULA-Final-04232025)), and CAS sells data separately for machine-learning use ([MIT guide](https://libguides.mit.edu/scifinder/term)). The current commercial terms and Information Use Policy could not be read. Verdict: needs licence, through CAS data licensing or custom services.

**ScienceDirect (Elsevier).** Elsevier's text and data mining policy covers non-commercial academic research; corporate subscribers must negotiate text and data mining with their account manager ([Elsevier TDM policy](https://www.elsevier.com/about/policies-and-standards/text-and-data-mining)). For `api.elsevier.com`, "an API key alone does not grant access", several use-case policies require non-commercial use, and Elsevier reserves rights over "text and data mining, AI training, and similar technologies" ([Elsevier API policies](https://dev.elsevier.com/policy.html)). Its AI product terms prohibit crawlers and require written permission to use content "in combination with an artificial intelligence tool" ([ScienceDirect AI terms](https://www.elsevier.com/legal/elsevier-website-terms-and-conditions/elsevier-sciencedirect-ai-personal-digital-subscription-terms-and-conditions)). API quotas are not confirmed. Verdict: needs licence; an existing client subscription is unlikely to cover ingestion into a third-party AI system. CC BY open-access articles are usable with attribution; CC BY-NC-ND articles are not usable commercially.

**AAPS journals.** The AAPS Journal and AAPS PharmSciTech are hybrid journals published by Springer Nature, and AAPS Open is fully open access ([The AAPS Journal](https://www.springer.com/12248); [AAPS Open](https://link.springer.com/journal/41120)); PharmSciTech open-access articles carry CC BY ([MPDL](https://oapublishing.mpdl.mpg.de/journals/Record/Springer-12249)). Springer Nature charges for commercial text and data mining through its TDM API and requires downloads to stay on a secure server "with no third-party access" ([Springer Nature TDM](https://www.springernature.com/gp/researchers/text-and-data-mining)), and states that "AI training and third-party access are not allowed unless explicitly licensed" ([Springer Nature AI guidance](https://group.springernature.com/gp/group/ai/ai-guidance-for-our-communities-and-partners)). The Open Access API returns JATS XML full text, takes the key as `api_key`, and allows 500 calls a day and 100 a minute on the free tier ([Open Access API](https://dev.springernature.com/docs/api-endpoints/open-access/)). Verdict: needs licence for paywalled articles; CC BY articles are usable now with attribution. Licensing contact: tdm@springernature.com.

### 4.6 Pharmacopoeias and the excipients handbook: named-user subscriptions

**Handbook of Pharmaceutical Excipients** is available only on MedicinesComplete; print ended with the 9th edition in 2020 ([Pharmaceutical Press](https://www.pharmaceuticalpress.com/product/handbook-of-pharmaceutical-excipients-ninth-edition/)). Its terms are the most explicit on the list: "Web and data scraping and text and data mining of our websites is prohibited", and permanent storage, derivative works and third-party access are barred ([Pharmaceutical Press Terms](https://www.pharmaceuticalpress.com/terms)). A separate page states that the publisher "prohibits use of our content for AI purposes and/or access by machine based tools", but "will consider applications ... for AI purposes on an individual basis" ([Pharmaceutical Press AI policy](https://pharmaceuticalpress.com/?p=146140)). Pricing is by quote. Verdict: needs licence.

**USP-NF** (online.uspnf.com, monthly updates, more than 5,000 monographs with DOIs) is a 12-month subscription priced per user. USP warns that sharing or displaying its content without consent can end the licence and lead to legal action ([USP unauthorised use](https://usp.org/node/10121); [USP purchase](https://www.usp.org/usp-nf-purchase)). The full licence text, including any AI clause, could not be retrieved. A 2025 public-sector contract shows USD 11.25 per user, which is not a list price ([Texas contract](https://www.pharmacy.texas.gov/files_pdf/contracts/515-25-209.pdf)). There is no API. Verdict: needs licence (contact uspnf-info@usp.org).

**European Pharmacopoeia** is online-only from the 12th edition, at pheur.edqm.eu ([Ph. Eur. Online](https://pheur.edqm.eu/home)). Seats are named, non-shareable and allow one session at a time, and IP authentication is not offered ([EDQM FAQ](https://faq.edqm.eu/x/WwQV)). Only user and result lists can be exported, as XLSX, CSV or HTML ([University of Milan guide](https://sba.unimi.it/system/files/2025-02/BD_European_Pharmacopoeia_guida.pdf)). A licence costs about GBP 550 a year through TSO ([TSO](https://tsoshop.co.uk/product/7704067/EP-Online)); EDQM's 11th-edition price was EUR 570 ([EDQM](https://edqm.eu/en/european-pharmacopoeia-ph-eur-10th-edition)). The EDQM terms of sale could not be retrieved, so any text and data mining or AI clause is not confirmed. Verdict: needs licence (EDQM HelpDesk).

**Interim approach.** Until licences are in place, the safe design for all three works is citation-only: store the monograph title, edition, section and DOI or URL, and direct users to their own licensed access. Do not store or display licensed text.

## 5. Attribution guide

| Source | Citation or credit to display |
|---|---|
| FDA | Source title and URL, with the date the copy was made (credit appreciated, not required) |
| EMA | "Source: European Medicines Agency, <URL>, accessed <month year>" in every copy |
| EC Union Register | "© European Union, <year>; Union Register of medicinal products, CC BY 4.0", indicating any changes |
| ICH | "© ICH, <guideline code and version>, <URL>"; label summaries as derived and not endorsed by ICH; no logo |
| PatentsView | USPTO, "Data Download Tables", PatentsView, access date |
| Google Patents Public Data | "Google Patents Public Data by IFI CLAIMS Patent Services and Google" |
| EPO OPS | Credit to the EPO recommended (not required by the OPS terms) |
| PubMed | "Courtesy of the U.S. National Library of Medicine", with no implied endorsement and a currency statement |
| CC BY open-access articles | Author, title, journal, DOI and licence |

## 6. Data volume

### 6.1 Method

Volumes were measured on 30 November 2026 without downloading the datasets: file sizes from header-only requests, counts from APIs and the sources' own index files, and page counts from a random sample of 10 PDFs per source. Passages (the units indexed for search) are estimated at 1.7 per page, and database space at about 10 KB per passage, both based on the platform's current corpus.

### 6.2 Documents to be indexed

| Source | Items | Original files | Average pages (sample) | Estimated passages | Estimated database |
|---|---|---|---|---|---|
| FDA guidance documents (drugs) | 1,004 (2,788 across all FDA centres) | 298 MB (exact, from FDA's listing) | 18.3 | about 31,000 | about 305 MB |
| EMA EPAR documents | 20,442 | about 6.6 GB (estimated) | 15.0 | about 520,000 | about 5.1 GB |
| EMA scientific guidelines | 751 human guideline pages | not measured | — | — | — |
| EMA product-specific bioequivalence guidance | 99 guidance pages | not measured | — | — | — |
| ICH guidelines (as republished by EMA) | 122 guideline pages | not measured | — | — | — |

### 6.3 Structured data (queried as data, not indexed)

| Source | Records | File size |
|---|---|---|
| Orange Book | 48,990 | 1.1 MB |
| Drugs@FDA | 29,491 | 5.8 MB |
| Inactive Ingredient Database | — | 0.6 MB |
| Drug Master File list | — | 51.5 MB |
| EMA medicines | 2,765 | — |

### 6.4 Literature

| Source | Records | Original files | Estimated database |
|---|---|---|---|
| PubMed (metadata and abstracts) | 41.5 million | 51.8 GB compressed | about 400 GB (assuming about one passage per record) |

### 6.5 Storage totals (measured sources only)

| Scope | Original files | Database | Total |
|---|---|---|---|
| FDA and EMA regulatory documents | 6.8 GB | 5.3 GB | about 12 GB |
| Including PubMed | 57.3 GB | 401.2 GB | about 459 GB |

### 6.6 Interpretation

- **FDA drug guidance is small:** about 31,000 passages, which indexes in roughly three hours on a standard laptop processor.
- **EPARs are most of the regulatory volume:** about 520,000 passages, which fits the current design but takes about two days to index on a laptop processor, or under an hour on a GPU. Since most EPARs concern individual medicines, adding only the reference products a project needs is more practical.
- **PubMed is not practical to copy in:** at about 400 GB of database, it should be searched live, with only the papers a project selects ingested.

### 6.7 Limits

- Page averages come from 10 PDFs per source and vary between runs; an earlier sample of 9 EPARs gave 12.6 pages and about 436,000 passages.
- Not measured: EMA guideline and ICH pages (each page holds several PDFs), FDA product-specific guidances and the Dissolution Methods Database (night-time crawling only), the patent APIs (keys required) and the licensed sources (sizes come with the licence).

## 7. Verification status

### 7.1 Confirmed on 30 November 2026

| Item | Result | Source |
|---|---|---|
| accessdata.fda.gov crawling rules | Product-specific guidance and dissolution paths are not disallowed; 30 s between requests, 11 pm–5 am US Eastern only, at most two concurrent requests | [robots.txt](https://www.accessdata.fda.gov/robots.txt) |
| EMA product-specific bioequivalence guidance | 99 entries in the scientific-guidelines JSON index | [EMA JSON data](https://www.ema.europa.eu/en/about-us/about-website/download-website-data-json-data-format) |
| ICH licence notice | Present in Q1 (2026), Q3C(R9), Q3D(R2), Q9(R1), M9, M13A and M7(R2); absent from Q8(R2), Q10, Q6A, Q3A(R2) and Q3B(R2) | [database.ich.org](https://database.ich.org/sites/default/files/Q8_R2_Guideline.pdf) |
| New ICH Q1 | Consolidated stability guideline at Step 4 on 17 November 2026, replacing Q1A–Q1F | [ICH Q1 (2026)](https://database.ich.org/sites/default/files/ICH_Q1_Step4_FinalGuideline_2026_1711.pdf) |
| EC Union Register dataset | JSON, 16.9 MB, 6,514 products, last updated 23 November 2026; Commission legal notice (CC BY 4.0) | [Union Register](https://ec.europa.eu/health/documents/community-register/html/index_en.htm) |
| Orange Book update schedule | Monthly, generally around the end of the second week | [Orange Book data files](https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files) |
| EPO OPS | Licence, no-royalty and no-attribution terms; free to 4 GB a week, EUR 2,800 a year above; OAuth authentication | [OPS terms](https://www.epo.org/en/service-support/ordering/ops-terms-and-conditions) |
| BigQuery pricing | First 1 TiB of queries a month free, then USD 6.25 per TiB | [BigQuery pricing](https://cloud.google.com/bigquery/pricing) |
| Springer Nature API | JATS XML full text for open access; free tier 500 calls/day, 100/min | [Open Access API](https://dev.springernature.com/docs/api-endpoints/open-access/) |
| PubMed large jobs | More than 100 requests: weekends or 9 pm–5 am US Eastern on weekdays | [NCBI policies](https://www.ncbi.nlm.nih.gov/home/about/policies/) |
| USPTO Open Data Portal API | Base URL, key header, weekly quotas and request rates as in the register | [ODP rate limits](https://data.uspto.gov/apis/api-rate-limits) |

### 7.2 Open items

| Item | How to close | Owner type |
|---|---|---|
| ich.org website terms; reuse terms for the five guidelines without a notice | Ask the ICH Secretariat | Team |
| EC Union Register decision and annex formats; update frequency | Inspect a product's documents in a browser | Team |
| Google Patents website terms | Legal reading of Google's terms (link-out only meanwhile) | Legal |
| EPO OPS JSON format; USPTO bulk file formats | Register for API access and inspect | Team |
| USPTO, EPO, Elsevier and Springer Nature API quotas after sign-up | Create free accounts and read the terms shown | Team |
| USP-NF licence text and AI clause | Ask USP (uspnf-info@usp.org) | Vendor |
| European Pharmacopoeia terms of sale | Ask the EDQM HelpDesk | Vendor |
| SciFinder commercial terms and Information Use Policy | Ask CAS, or review the client's existing contract | Vendor / client |
| Elsevier commercial text and data mining and AI licence | Client's Elsevier account manager | Vendor / client |
| Pharmaceutical Press AI access | Apply through the publisher's AI request route | Vendor |
| Springer Nature commercial text and data mining and AI licence | tdm@springernature.com | Vendor |

## 8. Recommendations

### 8.1 Ingestion order

1. **Structured FDA files** that drive generic tablet decisions: Orange Book, Drugs@FDA, the Inactive Ingredient Database, the Drug Master File list and the openFDA endpoints. They are public domain, come as bulk files and are simple to version by copy date.
2. **FDA guidance and product-specific guidances**, crawled at 30-second intervals (product-specific guidances at night only).
3. **EMA content** synchronised from the JSON index: scientific guidelines, product-specific bioequivalence guidance and, for a project's reference products, EPARs, with "Source: EMA, URL, accessed" in every citation.
4. **The EC Union Register** JSON dataset.
5. **ICH guidelines** with notices (Q1, Q3C, Q3D, Q9, M7, M9, M13A), with ICH copyright lines and change labels on generated text; the five older guidelines once the ICH Secretariat confirms their terms.
6. **Patents:** the USPTO Open Data Portal and PatentsView with an Orange Book patent cross-reference, BigQuery as the global layer, and EPO OPS within the free weekly allowance.
7. **PubMed metadata** from the yearly baseline.
8. **Dissolution Methods Database** last among the free sources, because its 2019 date limits its value.

**Gap to note.** The compendial and excipient knowledge a formulator uses every day is exactly what the platform cannot hold yet. That is where licensing has the most value, and where effort should be prioritised.

### 8.2 Legal review points

1. Confirm that the absence of a restriction permits commercial use for EMA and ICH content.
2. Confirm the ich.org website terms and the status of the five ICH guidelines without a notice.
3. Set a policy for displaying PubMed abstracts.
4. Record the no-automation rule for USPTO Patent Public Search, the Google Patents website, the European Patent Register website and the PATENTSCOPE web interface.

### 8.3 Licence negotiations

| Priority | Publisher | Content | What the agreement must cover |
|---|---|---|---|
| 1 | Pharmaceutical Press | Handbook of Pharmaceutical Excipients | AI-use application; storage, indexing and display to multiple users |
| 2 | USP | USP-NF | Enterprise or AI terms covering storage, indexing and display |
| 3 | EDQM | European Pharmacopoeia | Terms beyond named-user seats, including AI use |
| 4 | Elsevier | ScienceDirect | Commercial TDM and AI licence naming the platform, or a client-held licence that permits it |
| 5 | Springer Nature | AAPS journals | Commercial TDM and AI licence, or a client-held licence that permits it |
| 6 | CAS | SciFinder | Data licence for AI use |

Each agreement must explicitly cover storage, indexing in a third-party AI system and verbatim display to multiple client users, because the standard terms reviewed here exclude all three. The WIPO derivative licence (CHF 19,500 a year) and the EPO OPS paid tier can be deferred until usage shows they are needed.

## 9. Disclaimer

All verdicts in this register are inferences from published terms as of 30 November 2026. They are not legal advice. Every item marked **UNVERIFIED** or listed as open should be closed, and the register reviewed by legal counsel, before any source is used in production.
