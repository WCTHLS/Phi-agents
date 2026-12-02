# US FDA data sources: access, fields and how they connect

This document describes the free US sources that hold the data for generic drug research (steps 1–8 of the
research workflow): where to get each one, every field it provides, a shared glossary of what those fields
mean, and how the sources link to each other.

It covers **all dosage forms**. Filtering to a dosage form (for example oral tablets) is a later step and does
not change the structure described here.

- **Checked against the data:** every source marked *checked* was downloaded or queried on **2 December 2026**
  and its fields were read from the file or API itself.
- **From documentation only:** sources marked *documentation* are on `accessdata.fda.gov`, which asks automated
  users to visit only between 11 pm and 5 am US Eastern. Their fields are taken from FDA's description and must
  be confirmed before use.
- **Licence:** FDA and NLM content is public domain (FDA website policy); openFDA data is CC0. See
  `../data-source-licences-and-access.md` for terms, attribution and crawl rules.

## Contents

1. [Sources at a glance](#1-sources-at-a-glance)
2. [The identifiers that link the sources](#2-the-identifiers-that-link-the-sources)
3. [Entity-relationship diagram](#3-entity-relationship-diagram)
4. [Join reference: what each link depends on](#4-join-reference-what-each-link-depends-on)
5. [Sources and their fields](#5-sources-and-their-fields)
6. [Glossary](#6-glossary)
7. [Data problems to handle](#7-data-problems-to-handle)
8. [Not yet checked](#8-not-yet-checked)

---

## 1. Sources at a glance

| # | Source | What it answers | Access (bulk / API) | Format | Size (2 Dec 2026) | Updated | Status |
|---|---|---|---|---|---|---|---|
| 5.1 | Orange Book | Which product is the reference (RLD); patents and exclusivities | ZIP: `https://www.fda.gov/media/76860/download?attachment` · API: `https://api.fda.gov/drug/orangebook.json` | 3 `~`-delimited text files | 48,990 products · 22,598 patent rows · 2,461 exclusivity rows | Monthly | checked |
| 5.2 | Drugs@FDA | Approval history; links to letters, labels and reviews | ZIP: `https://www.fda.gov/media/89850/download?attachment` · API: `https://api.fda.gov/drug/drugsfda.json` | 12 tab-delimited text files | 29,503 applications · 52,108 products · 194,723 submissions · 81,693 documents | Every weekday | checked |
| 5.3 | Drugs@FDA documents (letters, labels, reviews) | FDA's own reviews of an application | PDF links in `ApplicationDocs.txt` (on `accessdata.fda.gov`) | PDF (older reviews often scanned) | 81,693 links, of which 7,894 reviews | With Drugs@FDA | index checked, PDFs not parsed |
| 5.4 | DailyMed (SPL labels) | The label: ingredients with UNII, physical description, label text | API: `https://dailymed.nlm.nih.gov/dailymed/services/v2/` · bulk: `https://dailymed.nlm.nih.gov/dailymed/spl-resources-all-drug-labels.cfm` | HL7 SPL XML (API also JSON) | 158,913 labels in the index file | Daily | checked |
| 5.5 | DailyMed mapping files | Links between labels, RxNorm and pharmacologic classes | `https://dailymed-data.nlm.nih.gov/public-release-files/` (`dm_spl_zip_files_meta_data.zip`, `rxnorm_mappings.zip`, `pharmacologic_class_mappings.zip`) | Pipe-delimited text | 158,913 · 470,447 · 94,591 rows | Daily | checked |
| 5.6 | openFDA drug label | The same labels as JSON, split into sections | API: `https://api.fda.gov/drug/label.json` · bulk: `https://download.open.fda.gov/drug/label/drug-label-0001-of-0014.json.zip` (14 parts) | JSON | 265,297 records | Frequent (last update 2 Dec 2026) | checked |
| 5.7 | NDC Directory | Every listed product and pack on the US market | API: `https://api.fda.gov/drug/ndc.json` · bulk: `https://download.open.fda.gov/drug/ndc/drug-ndc-0001-of-0001.json.zip` | JSON | 138,782 products | Daily | checked |
| 5.8 | Inactive Ingredient Database (IID) | Largest approved amount of each excipient per route and dosage form | ZIP: `https://www.fda.gov/media/195788/download?attachment` (October 2026; link changes each quarter, listed at `https://www.fda.gov/drugs/drug-approvals-and-databases/inactive-ingredients-database-download`) | Excel (.xls, .xlsx) + change-log CSV | 9,076 rows · 301 change-log rows | Quarterly | checked |
| 5.9 | UNII substance list | One code per substance, with cross-references | ZIP: `https://precision.fda.gov/uniisearch/archive/latest/UNII_Data.zip` | Tab-delimited text | 171,912 substances | Periodic (4 Aug 2026) | checked |
| 5.10 | GSRS substance records | Full substance record: names, salts, impurities, structure | API: `https://gsrs.ncats.nih.gov/api/v1/substances(<UNII>)?view=full` | JSON | — | Continuous | checked (1 record) |
| 5.11 | Paragraph IV certification list | Patent challenges already filed, 180-day status | Excel: `https://www.fda.gov/media/194880/download?attachment` (listed at `https://www.fda.gov/drugs/abbreviated-new-drug-application-anda/patent-certifications-and-suitability-petitions`) | Excel | 1,650 rows | Irregular (27 Oct 2026) | checked |
| 5.12 | Drug Master File (DMF) list | Who holds a supplier file for an API, excipient or packaging | Excel: `https://www.fda.gov/media/192069/download?attachment` (listed at `https://www.fda.gov/drugs/drug-master-files-dmfs/list-drug-master-files-dmfs`) | Excel (54 MB) | 41,672 DMFs | Quarterly (Q3 2026) | checked |
| 5.13 | Nitrosamine acceptable intake limits | AI limit per nitrosamine impurity, and its source API | Web page: `https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cder-nitrosamine-impurity-acceptable-intake-limits` | HTML, 6 tables | 285 limits + 5 smaller tables | Irregular (24 Sep 2026) | checked |
| 5.14 | Recalls (enforcement reports) | Recalled products and the reason | API: `https://api.fda.gov/drug/enforcement.json` · bulk: `https://download.open.fda.gov/drug/enforcement/drug-enforcement-0001-of-0001.json.zip` | JSON | 18,202 records | Weekly | checked |
| 5.15 | Drug shortages | Products in shortage and their status | API: `https://api.fda.gov/drug/shortages.json` · bulk: `https://download.open.fda.gov/drug/shortages/drug-shortages-0001-of-0001.json.zip` | JSON | 1,575 records | Daily | checked |
| 5.16 | FDA guidance documents | The rules: guidance on dissolution, BE, impurities, quality… | Index: `https://www.fda.gov/files/api/datatables/static/search-for-guidance.json` · PDFs via `/media/<id>/download` | JSON index + PDF | 2,789 guidances (1,004 from CDER) | Irregular | index checked, PDFs not parsed |
| 5.17 | Product-specific guidances (PSG) | FDA's BE and dissolution recommendations per product | Search: `https://www.accessdata.fda.gov/scripts/cder/psg/index.cfm` · listing: `https://www.fda.gov/drugs/guidances-drugs/product-specific-guidances-generic-drug-development` | PDF per product; listing export | — | Irregular | documentation |
| 5.18 | Dissolution Methods Database | Recommended dissolution test per product | `https://www.accessdata.fda.gov/scripts/cder/dissolution/index.cfm` | HTML table | — | Page says last updated Feb 2019 | documentation |
| 5.19 | USPTO patent data (outside FDA) | Patent claims for each listed patent | Open Data Portal: `https://api.uspto.gov/api/v1` (account and key required, also for bulk files) | JSON | — | Daily | waiting for an organisation account |

The openFDA bulk download index, with current file names for every openFDA dataset, is at
`https://api.fda.gov/download.json`. openFDA also publishes the official field definitions used in section 5:
`https://open.fda.gov/fields/<name>.yaml` (`druglabel`, `drugndc`, `drugenforcement`, `drugshortages`, `drugsfda`).

---

## 2. The identifiers that link the sources

Sources connect through a small set of identifiers. Where two sources share one, they can be joined exactly.
Where they do not, they can only be matched by name, and every such match must be confirmed by a person.

| Identifier | What it identifies | Example | Format notes |
|---|---|---|---|
| **Application number** | One FDA application (NDA, ANDA or BLA) | `020702` (Lipitor) | Six digits with leading zeros. Some sources prefix the type (`NDA020702`); the Paragraph IV list drops the zero (`20702`). |
| **Product number** | One strength or version within an application | `001` | Three digits with leading zeros; only meaningful together with the application number. |
| **UNII** | One substance, active or inactive | `48A5M73Z4Q` | 10 characters, letters and digits. Assigned by FDA's substance registration system (GSRS). |
| **Patent number** | One US patent | `8455524` | Digits; joins to USPTO. |
| **NDC** | One marketed product (`labeler-product`) or pack (`labeler-product-package`) | `58151-155` · `58151-155-77` | Hyphenated segments of varying length. |
| **SPL set ID** | One label, stable across versions | `a60cc18b-0631-4cf0-b021-9f52224ece65` | UUID. Each version also has its own document ID (`spl_id`). |
| **RXCUI** | One RxNorm drug concept | `259255` | Links DailyMed, openFDA and the UNII list to RxNorm. |
| **CAS number** | Chemical Abstracts registry number | `344423-98-9` | The IID stores it without dashes (`557040`). |

### Which identifiers each source carries

`●` exact join · `◐` present only sometimes or only after cleaning · `~` name match only · `?` from documentation, not checked

| Source | Application no. | Product no. | UNII | Patent no. | NDC | SPL set ID | RXCUI | Name only |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Orange Book | ● | ● | | ● | | | | ~ ingredient |
| Drugs@FDA | ● | ● | | | | | | |
| Drugs@FDA documents | ● | | | | | | | |
| DailyMed SPL | ● | | ● | | ● | ● | | |
| DailyMed mapping files | | | | | | ● | ● | |
| openFDA label | ◐ | | ◐ | | ◐ | ● | ◐ | |
| NDC Directory | ● | | ◐ | | ● | ◐ | ◐ | |
| IID | | | ● | | | | | ~ ingredient |
| UNII list | | | ● | | | | ● | ~ display name |
| GSRS | | | ● | | | | ● | ~ all names |
| Paragraph IV list | ◐ | | | | | | | ~ drug name |
| DMF list | | | | | | | | ~ subject |
| Nitrosamine limits | | | | | | | | ~ source API |
| Recalls | ◐ | | ◐ | | ◐ | ◐ | ◐ | ~ description |
| Shortages | ◐ | | ◐ | | ● | ◐ | ◐ | ~ generic name |
| FDA guidance | | | | | | | | topic search |
| Product-specific guidances | ? | | | | | | | ? ingredient |
| Dissolution Methods DB | | | | | | | | ? drug name |
| USPTO | | | | ● | | | | |

---

## 3. Entity-relationship diagram

Each box is a table or record type in a source; the key fields are listed (full field lists are in section 5).
Solid lines join on an exact identifier. Dotted lines are name matches that need confirmation. Labels say which
field joins to which.

```mermaid
erDiagram
    OB_PRODUCTS {
        string Appl_Type PK "N or A"
        string Appl_No PK "6 digits"
        string Product_No PK "3 digits"
        string Ingredient
        string DF_Route "dosage form;route"
        string RLD
    }
    OB_PATENT {
        string Appl_No FK
        string Product_No FK
        string Patent_No
        string Patent_Use_Code
    }
    OB_EXCLUSIVITY {
        string Appl_No FK
        string Product_No FK
        string Exclusivity_Code
    }
    DFDA_APPLICATIONS {
        string ApplNo PK
        string ApplType "NDA ANDA BLA"
        string SponsorName
    }
    DFDA_PRODUCTS {
        string ApplNo PK
        string ProductNo PK
        string Form
        string ActiveIngredient
    }
    DFDA_SUBMISSIONS {
        string ApplNo PK
        string SubmissionType PK "ORIG SUPPL"
        string SubmissionNo PK
        string SubmissionStatus
    }
    DFDA_APPLICATIONDOCS {
        string ApplNo FK
        string SubmissionType FK
        string SubmissionNo FK
        string ApplicationDocsTypeID
        string ApplicationDocsURL "PDF"
    }
    DFDA_TE {
        string ApplNo FK
        string ProductNo FK
        string TECode
    }
    SPL_LABEL {
        string setId PK
        string versionNumber
        string approval_id "e.g. NDA020702"
    }
    SPL_PRODUCT {
        string setId FK
        string ndc_product PK "labeler-product"
        string formCode
        string size_shape_score
    }
    SPL_INGREDIENT {
        string ndc_product FK
        string classCode "ACTIB ACTIM IACT"
        string UNII FK
        string quantity
    }
    OPENFDA_LABEL {
        string set_id FK
        string application_number
        string unii
    }
    DM_RXNORM_MAP {
        string SETID FK
        string RXCUI
    }
    NDC_PRODUCT {
        string product_ndc PK
        string application_number
        string spl_set_id
        string unii
    }
    UNII_RECORD {
        string UNII PK
        string DISPLAY_NAME
        string RN "CAS"
        string RXCUI
        string PUBCHEM
    }
    GSRS_SUBSTANCE {
        string approvalID PK "UNII"
        string names
        string relationships
    }
    IID_ROW {
        string UNII FK
        string ROUTE
        string DOSAGE_FORM
        string POTENCY_AMOUNT
        string MAXIMUM_DAILY_EXPOSURE
    }
    PIV_ROW {
        string RLD_NDA "brand + number in one cell"
        string DRUG_NAME
        string DOSAGE_FORM
    }
    DMF_ROW {
        string DMF_NO PK
        string TYPE
        string SUBJECT "free text"
    }
    NITROSAMINE_LIMIT {
        string Nitrosamine_Name
        string Source "API name"
        string AI_Limit
    }
    RECALL {
        string recall_number PK
        string openfda_product_ndc
        string openfda_application_number
    }
    SHORTAGE {
        string package_ndc
        string generic_name
    }
    PSG {
        string rld_application_no "documentation"
        string active_ingredient
    }
    DISSOLUTION_METHOD {
        string drug_name
        string dosage_form
    }
    USPTO_PATENT {
        string patent_number PK
    }
    GUIDANCE {
        string title
        string topics
    }

    OB_PRODUCTS ||--o{ OB_PATENT : "Appl_No + Product_No"
    OB_PRODUCTS ||--o{ OB_EXCLUSIVITY : "Appl_No + Product_No"
    OB_PATENT }o--|| USPTO_PATENT : "Patent_No = patent_number"
    DFDA_PRODUCTS |o--o| OB_PRODUCTS : "ApplNo + ProductNo = Appl_No + Product_No"
    DFDA_APPLICATIONS ||--o{ DFDA_PRODUCTS : "ApplNo"
    DFDA_APPLICATIONS ||--o{ DFDA_SUBMISSIONS : "ApplNo"
    DFDA_SUBMISSIONS ||--o{ DFDA_APPLICATIONDOCS : "ApplNo + SubmissionType + SubmissionNo"
    DFDA_PRODUCTS ||--o| DFDA_TE : "ApplNo + ProductNo"
    DFDA_APPLICATIONS ||--o{ SPL_LABEL : "ApplNo = approval_id digits"
    SPL_LABEL ||--o{ SPL_PRODUCT : "setId"
    SPL_PRODUCT ||--o{ SPL_INGREDIENT : "product"
    SPL_INGREDIENT }o--|| UNII_RECORD : "UNII"
    OPENFDA_LABEL |o--|| SPL_LABEL : "set_id = setId"
    DM_RXNORM_MAP }o--|| SPL_LABEL : "SETID = setId"
    DM_RXNORM_MAP }o--o| UNII_RECORD : "RXCUI"
    NDC_PRODUCT }o--|| SPL_PRODUCT : "product_ndc"
    NDC_PRODUCT }o--o| DFDA_APPLICATIONS : "application_number digits = ApplNo"
    UNII_RECORD ||--|| GSRS_SUBSTANCE : "UNII = approvalID"
    IID_ROW }o--|| UNII_RECORD : "UNII"
    PIV_ROW }o--o| DFDA_APPLICATIONS : "number in RLD_NDA, zero-padded = ApplNo"
    RECALL }o--o{ NDC_PRODUCT : "openfda.product_ndc"
    SHORTAGE }o--o| NDC_PRODUCT : "package_ndc"
    PSG }o--o| DFDA_APPLICATIONS : "RLD application no. (to confirm)"
    DMF_ROW }o..o{ UNII_RECORD : "SUBJECT ~ names (match)"
    NITROSAMINE_LIMIT }o..o| UNII_RECORD : "Source ~ names (match)"
    DISSOLUTION_METHOD }o..o{ OB_PRODUCTS : "drug name + dosage form (match)"
    PIV_ROW }o..o{ OB_PRODUCTS : "DRUG_NAME + DOSAGE_FORM + STRENGTH (fallback)"
```

The guidance index (`GUIDANCE`) has no product or substance identifier. It is reached by topic and text search,
so it has no relationship lines.

---

## 4. Join reference: what each link depends on

Measured on the files downloaded on 2 December 2026 unless marked.

| From → to | Field in first source | Field in second source | What the join depends on | Measured result | Risk |
|---|---|---|---|---|---|
| Orange Book products → patents / exclusivities | `Appl_No` + `Product_No` | same | Same file release | Exact | Low |
| Orange Book → Drugs@FDA | `Appl_No` + `Product_No` | `ApplNo` + `ProductNo` | Keep both as text with leading zeros | 23,778 of 23,778 tablet products found; Drugs@FDA has more products overall (52,108 vs 48,990) because it also covers BLAs and products not in the Orange Book | Low |
| Drugs@FDA applications → submissions → documents | `ApplNo` | `ApplNo` + `SubmissionType` + `SubmissionNo` | Trim padded spaces in `SubmissionType` (`"SUPPL     "`) | Exact | Low |
| Drugs@FDA → review PDFs | `ApplicationDocsTypeID` = Review | `ApplicationDocsURL` | FDA has published reviews; older ones may be scanned or missing | 938 of 1,230 tablet RLD applications have at least one review | Medium |
| Orange Book / Drugs@FDA → DailyMed label | `Appl_No` | SPL `approval/id/@extension` (`NDA020702`) or openFDA `openfda.application_number` | Add the type prefix; product still marketed with a current label | 36 of 40 sampled marketed tablet RLDs found | Low |
| DailyMed label → NDC Directory | SPL product `code` (NDC) | `product_ndc` | Same NDC format (`labeler-product`) | Exact | Low |
| DailyMed label → UNII list / GSRS | ingredient `UNII` | `UNII` / `approvalID` | None | Exact | Low |
| DailyMed label → IID | ingredient `UNII` + route + dosage form | `UNII` + `ROUTE` + `DOSAGE_FORM` | Same substance grade and same dosage-form wording | 11 of 12 Lipitor excipients matched; polyethylene glycol failed (label: "unspecified"; IID: specific grades) | Medium |
| DailyMed label → RxNorm | `setId` | `SETID` in `rxnorm_mappings.txt` | Mapping file version | Exact | Low |
| Orange Book → USPTO | `Patent_No` | patent number | None | Exact | Low |
| Orange Book → Paragraph IV list | `Appl_No` | number inside `RLD/NDA` (`Ziagen⏎20977`) | Extract the digits, pad to six | 1,575 of 1,650 rows joined; 64 rows have no number | Medium |
| UNII / GSRS → DMF list | substance names | `SUBJECT` | Spellings, salt names, `USP` suffixes, typos, intermediates | Atorvastatin: 48 active type II DMFs under 28 spellings | High |
| UNII / GSRS → nitrosamine limits | substance names | `Source` | API name; combinations and salts need GSRS synonyms | 270 of 285 rows matched on the first word of the API name | Medium |
| NDC Directory → recalls | `product_ndc` | `openfda.product_ndc` | Only when openFDA linked the recall; otherwise free text in `product_description` | Partial | Medium |
| NDC Directory → shortages | package NDC | `package_ndc` | Shortage record carries a package NDC | Partial | Medium |
| Drugs@FDA → product-specific guidance | `ApplNo` | RLD application number | From FDA documentation, not checked | Not checked | Unknown |
| Orange Book → Dissolution Methods DB | ingredient + dosage form | drug name + dosage form | Name and dosage-form wording | Not checked | Medium |
| Anything → FDA guidance | — | title, topics, text | Topic and full-text search | Search only | Medium |

---

## 5. Sources and their fields

Every field is listed with an example from the data. The meaning of shared concepts (application number,
dosage form, RLD and so on) is in the [glossary](#6-glossary); field-specific meanings are given here.

### 5.1 Orange Book — checked

Approved Drug Products with Therapeutic Equivalence Evaluations.

- **Bulk:** `https://www.fda.gov/media/76860/download?attachment` (landing page:
  `https://www.fda.gov/drugs/drug-approvals-and-databases/orange-book-data-files`)
- **API:** `https://api.fda.gov/drug/orangebook.json`; bulk JSON
  `https://download.open.fda.gov/drug/orangebook/drug-orangebook-0001-of-0001.json.zip`.
  **Do not use as the record:** openFDA keeps one use code per patent and drops repeated exclusivity codes
  (4,717 of 14,257 patent–use-code pairs and 132 exclusivity dates missing on 2 Dec 2026).
- **Format:** ZIP with three `~`-delimited text files with a header row. Dates are text (`Apr 18, 2027`).
- **Code lists not in the ZIP:** patent use codes and exclusivity codes are published separately by FDA
  (Orange Book preface and code lists on fda.gov).

**`products.txt`** — one row per approved product strength (48,990 rows)

| Field | Glossary | Example |
|---|---|---|
| `Ingredient` | Active ingredient | `BUDESONIDE` |
| `DF;Route` | Dosage form; Route (combined, split on `;`) | `AEROSOL, FOAM;RECTAL` |
| `Trade_Name` | Brand name | `UCERIS` |
| `Applicant` | Applicant (short name) | `SALIX` |
| `Strength` | Strength (free text) | `2MG/ACTUATION` |
| `Appl_Type` | Application type (`N` = NDA, `A` = ANDA) | `N` |
| `Appl_No` | Application number | `205613` |
| `Product_No` | Product number | `001` |
| `TE_Code` | Therapeutic equivalence code | `AB` |
| `Approval_Date` | Approval date (text; older products: `Approved Prior to Jan 1, 1982`) | `Oct 7, 2014` |
| `RLD` | Reference listed drug (`Yes`/`No`) | `Yes` |
| `RS` | Reference standard (`Yes`/`No`) | `No` |
| `Type` | Marketing status: `RX`, `OTC`, `DISCN` (discontinued) | `RX` |
| `Applicant_Full_Name` | Applicant (full name) | `SALIX PHARMACEUTICALS INC` |

**`patent.txt`** — one row per patent per product per use code (22,598 rows; 17,882 distinct patent–product pairs)

| Field | Glossary | Example |
|---|---|---|
| `Appl_Type`, `Appl_No`, `Product_No` | Keys to `products.txt` | `N`, `018613`, `001` |
| `Patent_No` | Patent number | `7560445` |
| `Patent_Expire_Date_Text` | Patent expiry date (text) | `Feb 1, 2027` |
| `Drug_Substance_Flag` | Drug substance patent (`Y`/blank) | `Y` |
| `Drug_Product_Flag` | Drug product patent (`Y`/blank) | `Y` |
| `Patent_Use_Code` | Patent use code | `U-986` |
| `Delist_Flag` | Delist request (`Y`/blank) | |
| `Submission_Date` | Patent submission date (text; blank for older listings) | `Jun 27, 2013` |

**`exclusivity.txt`** — one row per exclusivity per product (2,461 rows)

| Field | Glossary | Example |
|---|---|---|
| `Appl_Type`, `Appl_No`, `Product_No` | Keys to `products.txt` | `N`, `018680`, `001` |
| `Exclusivity_Code` | Exclusivity code | `D-193` |
| `Exclusivity_Date` | Exclusivity expiry date (text) | `Jun 28, 2027` |

### 5.2 Drugs@FDA — checked

- **Bulk:** `https://www.fda.gov/media/89850/download?attachment` (landing page:
  `https://www.fda.gov/drugs/drug-approvals-and-databases/drugsfda-data-files`)
- **API:** `https://api.fda.gov/drug/drugsfda.json` (nested JSON; field definitions in
  `https://open.fda.gov/fields/drugsfda.yaml`). Use the ZIP as the record.
- **Format:** ZIP with 12 tab-delimited text files, Latin-1, header row. Dates as `YYYY-MM-DD 00:00:00`.
  Some text columns are padded with spaces.

| File | Rows | Field | Glossary / meaning | Example |
|---|---|---|---|---|
| `Applications.txt` | 29,503 | `ApplNo` | Application number | `000159` |
| | | `ApplType` | Application type: `NDA` 5,927 · `ANDA` 23,088 · `BLA` 488 | `NDA` |
| | | `ApplPublicNotes` | Public notes on the application | |
| | | `SponsorName` | Applicant | `LILLY` |
| `Products.txt` | 52,108 | `ApplNo`, `ProductNo` | Application number, product number | `000159`, `001` |
| | | `Form` | Dosage form;route (same convention as Orange Book) | `TABLET;ORAL` |
| | | `Strength` | Strength | `500MG` |
| | | `ReferenceDrug` | Reference listed drug (`1`/`0`) | `0` |
| | | `DrugName` | Brand name | `SULFAPYRIDINE` |
| | | `ActiveIngredient` | Active ingredient | `SULFAPYRIDINE` |
| | | `ReferenceStandard` | Reference standard (`1`/`0`) | `0` |
| `Submissions.txt` | 194,723 | `ApplNo` | Application number | `000004` |
| | | `SubmissionClassCodeID` | Submission class (lookup) | `3` |
| | | `SubmissionType` | `ORIG` (original, 28,030) or `SUPPL` (supplement, 166,693) | `SUPPL` |
| | | `SubmissionNo` | Submission number within the application | `11` |
| | | `SubmissionStatus` | `AP` approved (193,538) · `TA` tentative approval (1,183) · `CR` complete response (1) | `AP` |
| | | `SubmissionStatusDate` | Date of the status | `1987-05-26` |
| | | `SubmissionsPublicNotes` | Public notes | |
| | | `ReviewPriority` | `STANDARD`, `PRIORITY`, `UNKNOWN`, `N/A`, `901 REQUIRED`, `901 ORDER`, blank | `STANDARD` |
| `ApplicationDocs.txt` | 81,693 | `ApplicationDocsID` | Document row ID | `1` |
| | | `ApplicationDocsTypeID` | Document type (lookup): letter 37,585 · label 30,125 · review 7,894 · … | `1` |
| | | `ApplNo`, `SubmissionType`, `SubmissionNo` | Keys to the submission | `004782`, `SUPPL`, `125` |
| | | `ApplicationDocsTitle` | Title (often `0`) | `0` |
| | | `ApplicationDocsURL` | Link to the PDF (`http://www.accessdata.fda.gov/…`) | `…/appletter/2003/04782slr125ltr.pdf` |
| | | `ApplicationDocsDate` | Document date | `2003-07-28` |
| `MarketingStatus.txt` | 52,698 | `MarketingStatusID`, `ApplNo`, `ProductNo` | Marketing status of a product (lookup) | `3`, `000004`, `004` |
| `TE.txt` | 26,988 | `ApplNo`, `ProductNo`, `MarketingStatusID`, `TECode` | Therapeutic equivalence code per product | `004782`, `001`, `1`, `AB` |
| `SubmissionPropertyType.txt` | 323,397 | `ApplNo`, `SubmissionType`, `SubmissionNo`, `SubmissionPropertyTypeCode`, `SubmissionPropertyTypeID` | Extra property of a submission: `Orphan` (3,693) or `Null` | `000159`, `ORIG`, `1`, `Null`, `0` |
| `Join_Submission_ActionTypes_Lookup.txt` | 210,709 | `SubmissionType`, `j_submissionActionTypeID`, `ApplNo`, `SubmissionNo`, `ActionTypes_LookupID` | Links a submission to its action types | `SUPPL`, `1`, `017866`, `29`, `30` |
| `ApplicationsDocsType_Lookup.txt` | 62 | `ApplicationDocsType_Lookup_ID`, `ApplicationDocsType_Lookup_Description` | Document type codes (see glossary: Drugs@FDA document type) | `3`, `Review` |
| `MarketingStatus_Lookup.txt` | 5 | `MarketingStatusID`, `MarketingStatusDescription` | `1` Prescription · `2` Over-the-counter · `3` Discontinued · `4` None (tentative approval) · `5` For further manufacturing use | |
| `SubmissionClass_Lookup.txt` | 28 | `SubmissionClassCodeID`, `SubmissionClassCode`, `SubmissionClassCodeDescription` | Submission class codes (see glossary) | `1`, `BIOEQUIV`, `Bioequivalence` |
| `ActionTypes_Lookup.txt` | 59 | `ActionTypes_LookupID`, `ActionTypes_LookupDescription`, `SupplCategoryLevel1Code`, `SupplCategoryLevel2Code` | Action types of supplements (see glossary) | `2`, `Efficacy`, `EFFICACY`, `NOT APPLICABLE` |

### 5.3 Drugs@FDA documents — index checked, PDFs not parsed

Letters, labels, reviews and other documents linked from `ApplicationDocs.txt`. The PDFs are on
`accessdata.fda.gov` (night-time access only for automated users). The content is unstructured; useful parts for
formulation research are the chemistry, biopharmaceutics and clinical pharmacology reviews. Older reviews are
often scanned images with redactions. Fields are those of `ApplicationDocs.txt` above.

### 5.4 DailyMed structured product labels (SPL) — checked

- **API:** `https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name=<name>` (search);
  `https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/<setid>.xml` (one label). The `application_number`
  search parameter returned no results in testing; find labels by application number through the openFDA label
  API (`openfda.application_number`) or the NDC Directory.
- **Bulk:** full releases and daily/monthly updates listed at
  `https://dailymed.nlm.nih.gov/dailymed/spl-resources-all-drug-labels.cfm` (for example
  `dm_spl_release_human_rx_part1.zip` … `part6`, `dm_spl_daily_update_<MMDDYYYY>.zip`).
- **Format:** HL7 SPL XML, namespace `urn:hl7-org:v3`. Sections are coded with LOINC.

| Element (XPath, simplified) | Glossary / meaning | Example (Lipitor) |
|---|---|---|
| `document/setId/@root` | SPL set ID | `a60cc18b-0631-4cf0-b021-9f52224ece65` |
| `document/id/@root` | SPL document ID (this version) | `dd011a82-…` |
| `document/versionNumber/@value` | SPL version | `8` |
| `document/effectiveTime/@value` | Effective date of this version | `20240415` |
| `document/code/@displayName` | Document type | `HUMAN PRESCRIPTION DRUG LABEL` |
| `…/author/…/representedOrganization/name` | Labeler | `Viatris Specialty LLC` |
| `manufacturedProduct/name` | Brand name | `Lipitor` |
| `manufacturedProduct/formCode/@displayName` | Dosage form (SPL terminology) | `TABLET, FILM COATED` |
| `manufacturedProduct/code/@code` | NDC (product) | `58151-155` |
| `manufacturedProduct/asEntityWithGeneric/genericMedicine/name` | Generic name | `atorvastatin calcium` |
| `ingredient/@classCode` | Ingredient role: `ACTIB`, `ACTIM`, `ACTIR` (active), `IACT` (inactive) | `ACTIM` |
| `ingredient/ingredientSubstance/name` | Ingredient name | `ATORVASTATIN CALCIUM TRIHYDRATE` |
| `ingredient/ingredientSubstance/code/@code` | UNII | `48A5M73Z4Q` |
| `ingredient/quantity/numerator/@value`, `@unit` | Strength of the active ingredient (inactive ingredients usually have no amount) | `10 mg` |
| `ingredient/ingredientSubstance/activeMoiety/…/code` | Active moiety UNII | |
| `asContent/containerPackagedProduct/code/@code` | NDC (package) | `58151-155-77` |
| `…/routeCode/@displayName` | Route | `ORAL` |
| `subjectOf/approval/id/@extension` | Application number with type | `NDA020702` |
| `subjectOf/marketingAct/effectiveTime/low/@value` | Marketing start date | |
| `characteristic SPLCOLOR` | Colour | `WHITE` |
| `characteristic SPLSHAPE` | Shape (with `originalText`) | `OVAL` (`elliptical`) |
| `characteristic SPLSIZE` | Size in mm (longest dimension) | `10 mm` |
| `characteristic SPLSCORE` | Number of score lines (1 = unscored) | `1` |
| `characteristic SPLIMPRINT` | Imprint | `10;VLE;155` |
| `characteristic SPLCMBPRDTP` | Combination product type | `Type 0: Not a Combination Product` |
| `section/code/@displayName` + `section/text` | Label sections (LOINC-coded): Description, Indications & Usage, Dosage & Administration, Dosage Forms & Strengths, Contraindications, Warnings & Precautions, Adverse Reactions, Drug Interactions, Use in Specific Populations, Overdosage, Clinical Pharmacology, Pharmacokinetics, Nonclinical Toxicology, Clinical Studies, How Supplied, Patient Information, Package Label | `DESCRIPTION SECTION` |

### 5.5 DailyMed mapping files — checked

From `https://dailymed-data.nlm.nih.gov/public-release-files/`. Pipe-delimited, header row.

| File | Rows | Field | Meaning | Example |
|---|---|---|---|---|
| `dm_spl_zip_files_meta_data.txt` | 158,913 | `SETID` | SPL set ID | `a661a6c8-0eb3-…` |
| | | `ZIP_FILE_NAME` | File name in the bulk release | `20200524_a661a6c8-….zip` |
| | | `UPLOAD_DATE` | Upload date of the current version | `05/26/2020` |
| | | `SPL_VERSION` | Current version | `1` |
| | | `TITLE` | `DRUG NAME [LABELER]` | `PRAVACHOL (PRAVASTATIN SODIUM) TABLET [E.R. SQUIBB & SONS, L.L.C.]` |
| `rxnorm_mappings.txt` | 470,447 | `SETID`, `SPL_VERSION` | Label and version | `00002127-…`, `1` |
| | | `RXCUI` | RxNorm concept | `108204` |
| | | `RXSTRING` | RxNorm name | `BETADINE 5 % Topical Spray` |
| | | `RXTTY` | RxNorm term type (e.g. `PSN`, `SCD`, `SBD`) | `PSN` |
| `pharmacologic_class_mappings.txt` | 94,591 | `SPL_SETID`, `SPL_VERSION`, `PHARMA_SETID`, `PHARMA_VERSION` | Label → pharmacologic class indexing document | `000155a8-…`, `31`, `c29a4f1b-…`, `2` |

### 5.6 openFDA drug label — checked

- **API:** `https://api.fda.gov/drug/label.json` (e.g. `?search=openfda.application_number:"NDA020702"`)
- **Bulk:** 14 parts, `https://download.open.fda.gov/drug/label/drug-label-0001-of-0014.json.zip` … `0014`
- **Format:** JSON; each label section is an array of text. Most sections also have a `<section>_table` field
  holding tables from that section as HTML (not listed separately below). Not every label has every section.

Record identity fields: `id` (SPL document ID), `set_id` (SPL set ID), `version`, `effective_time`.
The `openfda` block is described in [5.6.1](#561-the-openfda-block). Label section fields, with openFDA's definitions:

| Field | Meaning (openFDA definition) |
|---|---|
| `abuse[]` | Information about the types of abuse that can occur with the drug and adverse reactions pertinent to those types of abuse, primarily based on human data. |
| `accessories[]` | Documentation forthcoming. |
| `active_ingredient[]` | A list of the active, medicinal ingredients in the drug product. |
| `adverse_reactions[]` | Information about undesirable effects, reasonably associated with use of the drug, that may occur as part of the pharmacological action of the drug or may be unpredictable in its occurrence. |
| `alarms[]` | Documentation forthcoming. |
| `animal_pharmacology_and_or_toxicology[]` | Information from studies of the drug in animals, if the data were not relevant to nor included in other parts of the labeling. |
| `ask_doctor[]` | Information about when a doctor should be consulted about existing conditions or sumptoms before using the drug product, including all warnings for persons with certain preexisting conditions (excluding pregnancy) and all warnings |
| `ask_doctor_or_pharmacist[]` | Information about when a doctor or pharmacist should be consulted about drug/drug or drug/food interactions before using a drug product. |
| `assembly_or_installation_instructions[]` | Documentation forthcoming. |
| `boxed_warning[]` | Information about contraindications or serious warnings, particularly those that may lead to death or serious injury. |
| `calibration_instructions[]` | Documentation forthcoming. |
| `carcinogenesis_and_mutagenesis_and_impairment_of_fertility[]` | Information about carcinogenic, mutagenic, or fertility impairment potential revealed by studies in animals. |
| `cleaning[]` | Documentation forthcoming. |
| `clinical_pharmacology[]` | Information about the clinical pharmacology and actions of the drug in humans. |
| `clinical_studies[]` | This field may contain references to clinical studies in place of detailed discussion in other sections of the labeling. |
| `compatible_accessories[]` | Documentation forthcoming. |
| `components[]` | Documentation forthcoming. |
| `contraindications[]` | Information about situations in which the drug product is contraindicated or should not be used because the risk of use clearly outweighs any possible benefit, including the type and nature of reactions that have been reported. |
| `controlled_substance[]` | Information about the schedule in which the drug is controlled by the Drug Enforcement Administration, if applicable. |
| `dependence[]` | Information about characteristic effects resulting from both psychological and physical dependence that occur with the drug, the quantity of drug over a period of time that may lead to tolerance or dependence, details of adverse e |
| `description[]` | General information about the drug product, including the proprietary and established name of the drug, the type of dosage form and route of administration to which the label applies, qualitative and quantitative ingredient inform |
| `diagram_of_device[]` | Documentation forthcoming. |
| `disposal_and_waste_handling[]` | No definition published by openFDA. |
| `do_not_use[]` | Information about all contraindications for use. |
| `dosage_and_administration[]` | Information about the drug product’s dosage and administration recommendations, including starting dose, dose range, titration regimens, and any other clinically sigificant information that affects dosing recommendations. |
| `dosage_forms_and_strengths[]` | Information about all available dosage forms and strengths for the drug product to which the labeling applies. |
| `drug_abuse_and_dependence[]` | Information about whether the drug is a controlled substance, the types of abuse that can occur with the drug, and adverse reactions pertinent to those types of abuse. |
| `drug_and_or_laboratory_test_interactions[]` | Information about any known interference by the drug with laboratory tests. |
| `drug_interactions[]` | Information about and practical guidance on preventing clinically significant drug/drug and drug/food interactions that may occur in people taking the drug. |
| `effective_time` | Date reference to the particular version of the labeling document. |
| `environmental_warning[]` | No definition published by openFDA. |
| `food_safety_warning[]` | No definition published by openFDA. |
| `general_precautions[]` | Information about any special care to be exercised for safe and effective use of the drug. |
| `geriatric_use[]` | Information about any limitations on any geriatric indications, needs for specific monitoring, hazards associated with use of the drug in the geriatric population. |
| `guaranteed_analysis_of_feed[]` | Documentation forthcoming. |
| `health_care_provider_letter[]` | Documentation forthcoming. |
| `health_claim[]` | Documentation forthcoming. |
| `how_supplied[]` | Information about the available dosage forms to which the labeling applies, and for which the manufacturer or distributor is responsible. |
| `id` | The document ID, A globally unique identifier (GUID) for the particular revision of a labeling document. |
| `inactive_ingredient[]` | A list of inactive, non-medicinal ingredients in a drug product. |
| `indications_and_usage[]` | A statement of each of the drug product’s indications for use, such as for the treatment, prevention, mitigation, cure, or diagnosis of a disease or condition, or of a manifestation of a recognized disease or condition, or for the |
| `information_for_owners_or_caregivers[]` | Documentation forthcoming. |
| `information_for_patients[]` | Information necessary for patients to use the drug safely and effectively, such as precautions concerning driving or the concomitant use of other substances that may have harmful additive effects. |
| `instructions_for_use[]` | Information about safe handling and use of the drug product. |
| `intended_use_of_the_device[]` | Documentation forthcoming. |
| `keep_out_of_reach_of_children[]` | Information pertaining to whether the product should be kept out of the reach of children, and instructions about what to do in the case of accidental contact or ingestion, if appropriate. |
| `labor_and_delivery[]` | Information about the drug’s use during labor or delivery, whether or not the use is stated in the indications section of the labeling, including the effect of the drug on the mother and fetus, on the duration of labor or delivery |
| `laboratory_tests[]` | Information on laboratory tests helpful in following the patient’s response to the drug or in identifying possible adverse reactions. |
| `mechanism_of_action[]` | Information about the established mechanism(s) of the drug’s action in humans at various levels (for example receptor, membrane, tissue, organ, whole body). |
| `microbiology[]` | Documentation forthcoming. |
| `nonclinical_toxicology[]` | Information about toxicology in non-human subjects. |
| `nonteratogenic_effects[]` | Other information about the drug’s effects on reproduction and the drug’s use during pregnancy, if the information is relevant to the safe and effective use of the drug. |
| `nursing_mothers[]` | Information about excretion of the drug in human milk and effects on the nursing infant, including pertinent adverse effects observed in animal offspring. |
| `other_safety_information[]` | Information about safe use and handling of the product that may not have been specified in another field. |
| `overdosage[]` | Information about signs, symptoms, and laboratory findings of acute ovedosage and the general principles of overdose treatment. |
| `package_label_principal_display_panel[]` | The content of the principal display panel of the product package, usually including the product’s name, dosage forms, and other key information about the drug product. |
| `patient_medication_information[]` | Information or instructions to patients about safe use of the drug product, sometimes including a reference to a patient medication guide or counseling materials. |
| `pediatric_use[]` | Information about any limitations on any pediatric indications, needs for specific monitoring, hazards associated with use of the drug in any subsets of the pediatric population (such as neonates, infants, children, or adolescents |
| `pharmacodynamics[]` | Information about any biochemical or physiologic pharmacologic effects of the drug or active metabolites related to the drug’s clinical effect in preventing, diagnosing, mitigating, curing, or treating disease, or those related to |
| `pharmacogenomics[]` | Documentation forthcoming. |
| `pharmacokinetics[]` | Information about the clinically significant pharmacokinetics of a drug or active metabolites, for instance pertinent absorption, distribution, metabolism, and excretion parameters. |
| `precautions[]` | Information about any special care to be exercised for safe and effective use of the drug. |
| `pregnancy[]` | Information about effects the drug may have on pregnant women or on a fetus. |
| `pregnancy_or_breast_feeding[]` | Documentation forthcoming. |
| `purpose[]` | Information about the drug product’s indications for use. |
| `questions[]` | A telephone number of a source to answer questions about a drug product. |
| `recent_major_changes[]` | A list of the section(s) that contain substantive changes that have been approved by FDA in the product labeling. |
| `references[]` | This field may contain references when prescription drug labeling must summarize or otherwise relay on a recommendation by an authoritative scientific body, or on a standardized methodology, scale, or technique, because the inform |
| `residue_warning[]` | Documentation forthcoming. |
| `risks[]` | Documentation forthcoming. |
| `route[]` | Documentation forthcoming. |
| `safe_handling_warning[]` | Documentation forthcoming. |
| `set_id` | The Set ID, A globally unique identifier (GUID) for the labeling, stable across all versions or revisions. |
| `spl_indexing_data_elements[]` | Documentation forthcoming. |
| `spl_medguide[]` | Information about the patient medication guide that accompanies the drug product. |
| `spl_patient_package_insert[]` | Information necessary for patients to use the drug safely and effectively. |
| `spl_product_data_elements[]` | Usually a list of ingredients in a drug product. |
| `spl_unclassified_section[]` | Information not classified as belonging to one of the other fields. |
| `statement_of_identity[]` | Documentation forthcoming. |
| `stop_use[]` | Information about when use of the drug product should be discontinued immediately and a doctor consulted. |
| `storage_and_handling[]` | Information about safe storage and handling of the drug product. |
| `summary_of_safety_and_effectiveness[]` | Documentation forthcoming. |
| `teratogenic_effects[]` | _Pregnancy category A_: Adequate and well-controlled studies in pregnant women have failed to demonstrate a risk to the fetus in the first trimester of pregnancy, and there is no evidence of a risk in later trimesters. |
| `troubleshooting[]` | Documentation forthcoming. |
| `use_in_specific_populations[]` | Information about use of the drug by patients in specific populations, including pregnant women and nursing mothers, pediatric patients, and geriatric patients. |
| `user_safety_warnings[]` | When a drug can pose a hazard to human health by contact, inhalation, ingestion, injection, or by any exposure, this field contains information which can prevent or decrease the possibility of harm. |
| `version` | A sequentially increasing number identifying the particular version of a document, starting with `1`. |
| `warnings[]` | Information about serious adverse reactions and potential safety hazards, including limitations in use imposed by those hazards and steps that should be taken if they occur. |
| `warnings_and_cautions[]` | Documentation forthcoming. |
| `when_using[]` | Information about side effects that people may experience, and the substances (e.g. |

#### 5.6.1 The openFDA block

openFDA adds this block to label, NDC, recall and shortage records when it can link the record to a product. It
is how those datasets join to each other and to the identifiers in section 2. Fields are arrays.

| Field | Meaning (openFDA definition) |
|---|---|
| `openfda.application_number[]` | This corresponds to the NDA, ANDA, or BLA number reported by the labeler for products which have the corresponding Marketing Category designated. |
| `openfda.brand_name[]` | Brand or trade name of the drug product. |
| `openfda.generic_name[]` | Generic name(s) of the drug product. |
| `openfda.is_original_packager` | Whether or not the drug has been repackaged for distribution. |
| `openfda.manufacturer_name[]` | Name of manufacturer or company that makes this drug product, corresponding to the labeler code segment of the NDC. |
| `openfda.nui[]` | Unique identifier applied to a drug concept within the National Drug File Reference Terminology (NDF-RT). |
| `openfda.original_packager_product_ndc[]` | This ndc identifies the original packager. |
| `openfda.package_ndc[]` | This number, known as the NDC, identifies the labeler, product, and trade package size. |
| `openfda.pharm_class_cs[]` | Chemical structure classification of the drug product’s pharmacologic class. |
| `openfda.pharm_class_epc[]` | Established pharmacologic class associated with an approved indication of an active moiety (generic drug) that the FDA has determined to be scientifically valid and clinically meaningful. |
| `openfda.pharm_class_pe[]` | Physiologic effect or pharmacodynamic effect—tissue, organ, or organ system level functional activity—of the drug’s established pharmacologic class. |
| `openfda.pharm_class_moa[]` | Mechanism of action of the drug—molecular, subcellular, or cellular functional activity—of the drug’s established pharmacologic class. |
| `openfda.product_ndc[]` | The labeler manufacturer code and product code segments of the NDC number, separated by a hyphen. |
| `openfda.product_type[]` | No definition published by openFDA. |
| `openfda.route[]` | The route of administation of the drug product. |
| `openfda.rxcui[]` | The RxNorm Concept Unique Identifier. |
| `openfda.spl_id[]` | Unique identifier for a particular version of a Structured Product Label for a product. |
| `openfda.spl_set_id[]` | Unique identifier for the Structured Product Label for a product, which is stable across versions of the label. |
| `openfda.substance_name[]` | The list of active ingredients of a drug product. |
| `openfda.unii[]` | Unique Ingredient Identifier, which is a non-proprietary, free, unique, unambiguous, non-semantic, alphanumeric identifier based on a substance’s molecular structure and/or descriptive information. |
| `openfda.upc[]` | Universal Product Code |

### 5.7 NDC Directory — checked

- **API:** `https://api.fda.gov/drug/ndc.json` · **Bulk:** `https://download.open.fda.gov/drug/ndc/drug-ndc-0001-of-0001.json.zip`
- FDA also publishes the NDC Directory as text and Excel files (`ndctext.zip`, `ndcxls.zip`) on
  `accessdata.fda.gov` (not checked).

| Field | Meaning (openFDA definition) |
|---|---|
| `product_id` | ProductID is a concatenation of the NDC product code and SPL documentID. |
| `product_ndc` | The labeler manufacturer code and product code segments of the NDC number, separated by a hyphen. |
| `spl_id` | Unique identifier for a particular version of a Structured Product Label for a product. |
| `product_type` | Type of drug product |
| `finished` | Details whether the product is finished or not. |
| `brand_name` | Brand or trade name of the drug product. |
| `brand_name_base` | The base of the brand name excluding its suffix. |
| `brand_name_suffix` | A suffix to the proprietary name, a value here should be appended to the ProprietaryName field to obtain the complete name of the product. |
| `generic_name` | Generic name(s) of the drug product. |
| `dosage_form` | The drug’s dosage form. There is no standard, but values may include terms like `tablet` or `solution for injection`. |
| `route` | The route of administation of the drug product. |
| `marketing_start_date` | This is the date that the labeler indicates was the start of its marketing of the drug product. |
| `marketing_end_date` | This is the date the product will no longer be available on the market. |
| `marketing_category` | Product types are broken down into several potential Marketing Categories, such as NDA/ANDA/BLA, OTC Monograph, or Unapproved Drug. |
| `application_number` | This corresponds to the NDA, ANDA, or BLA number reported by the labeler for products which have the corresponding Marketing Category designated. |
| `pharm_class` | These are the reported pharmacological class categories corresponding to the SubstanceNames listed above. |
| `dea_schedule` | This is the assigned DEA Schedule number as reported by the labeler. Values: 1 = CI; 2 = CII; 3 = CIII; 4 = CIV; 5 = CV |
| `listing_expiration_date` | This is the date when the listing record will expire if not updated or certified by the firm. |
| `active_ingredients.name` | The names of the active, medicinal ingredients in the drug product. |
| `active_ingredients.strength` | The strength of the active, medicinal ingredients in the drug product. |
| `packaging.package_ndc` | This number, known as the NDC, identifies the labeler, product, and trade package size. |
| `packaging.description` | A description of the size and type of packaging in sentence form. |
| `packaging.marketing_start_date` | This is the date that the labeler indicates was the start of its marketing of the drug product. |
| `packaging.marketing_end_date` | This is the date the product will no longer be available on the market. |
| `packaging.sample` | Indicates whether this is a sample packaging or not. |

Plus the openFDA block fields `openfda.is_original_packager`, `manufacturer_name`, `nui`, `pharm_class_cs`,
`pharm_class_epc`, `pharm_class_moa`, `pharm_class_pe`, `rxcui`, `spl_set_id`, `unii`, `upc`.

### 5.8 Inactive Ingredient Database (IID) — checked

- **Bulk:** quarterly ZIP; October 2026 is `https://www.fda.gov/media/195788/download?attachment`
  (`iig_october_2026.zip`). The link changes each quarter; the current one is listed on
  `https://www.fda.gov/drugs/drug-approvals-and-databases/inactive-ingredients-database-download`.
- **Search:** `https://www.accessdata.fda.gov/scripts/cder/iig/index.cfm`
- **Format:** ZIP with `IIR_OCOMM.xlsx` (and `.xls`), `Change_Log_Data.csv` (and `.xls`).

**`IIR_OCOMM.xlsx`, sheet `IIR`** — one row per excipient, route and dosage form (9,076 rows; 4,769 oral)

| Field | Glossary | Example |
|---|---|---|
| `INGREDIENT_NAME` | Inactive ingredient | `MAGNESIUM STEARATE` |
| `ROUTE` | Route | `ORAL` |
| `DOSAGE_FORM` | Dosage form (specific, e.g. 20+ tablet types) | `TABLET, FILM COATED` |
| `CAS_NUMBER` | CAS number, without dashes | `557040` |
| `UNII` | UNII (present on every row) | `70097M6I30` |
| `POTENCY_AMOUNT` | Maximum potency per unit dose | `0.8` |
| `POTENCY_UNIT` | Unit of the above | `mg` |
| `MAXIMUM_DAILY_EXPOSURE` | Maximum daily exposure | `96` |
| `MAXIMUM_DAILY_EXPOSURE_UNIT` | Unit of the above | `mg` |
| `RECORD_UPDATED` | Last update of the row (often blank) | |

Each oral row has **either** a per-unit maximum **or** a daily maximum, never both (1,703 vs 2,592 oral rows).

**`Change_Log_Data.csv`** — changes between quarterly snapshots (301 rows)

| Field | Meaning | Example |
|---|---|---|
| `Change ID` | Change identifier (a change can span two snapshot rows) | `1468` |
| `Snapshot Date` | Quarter | `Q3 2026` |
| `Inactive Ingredient`, `Route Of Administration`, `Dosage Form` | Row affected | `CROSCARMELLOSE`, `ORAL`, `TABLET` |
| `Maximum Potency per Unit Dose`, `Maximum Daily Exposure`, `Maximum Daily Exposure UOM` | Values in that snapshot | `—`, `80`, `mg` |
| `Status` | Change status: `R` (260), `D` (21), `C` (20); meaning not stated in the file | `C` |

### 5.9 UNII substance list — checked

- **Bulk:** `https://precision.fda.gov/uniisearch/archive/latest/UNII_Data.zip` (redirects to a dated archive;
  `UNII_Data_20260804.zip` on 2 Dec 2026). Names file: `https://precision.fda.gov/uniisearch/archive/latest/UNIIs.zip`.
- **Format:** tab-delimited UTF-8 text with a README.

**`UNII_Records_<date>.txt`** — one row per substance (171,912 rows)

| Field | Meaning (from FDA's README) | Example |
|---|---|---|
| `UNII` | UNII | `0001H6R5H1` |
| `DISPLAY_NAME` | Preferred substance name | `CEROUS SALICYLATE` |
| `RN` | CAS registry number | `526-17-0` |
| `EC` | European Chemicals Agency number (EINECS) | |
| `NCIT` | NCI Thesaurus concept code | |
| `RXCUI` | RxNorm ingredient concept | |
| `PUBCHEM` | PubChem compound ID | `76966289` |
| `SMSID` | EMA substance ID (SPOR SMS) | |
| `EPA_CompTox` | EPA substance ID | `DTXSID90200572` |
| `CATALOGUE_OF_LIFE`, `ITIS`, `NCBI`, `PLANTS`, `POWO`, `GRIN`, `MPNS` | Organism IDs for natural substances | |
| `INN_ID` | WHO International Nonproprietary Name number | |
| `USAN_ID` | United States Adopted Name code | |
| `DAILYMED` | Whether the UNII appears in DailyMed listings | |
| `MF` | Molecular formula | `3C7H5O3.Ce` |
| `INCHIKEY` | InChIKey | `RBJPAJHTYHKKTB-UHFFFAOYSA-K` |
| `SMILES` | SMILES structure | `[Ce+3].c1(ccccc1O)…` |
| `INGREDIENT_TYPE` | Intended role: Ingredient Substance (171,162), Ionic Moiety, Specified Substance, Unspecified Ingredient, Molecular Fragment | `INGREDIENT SUBSTANCE` |
| `UTF8_DISPLAY_NAME` | Display name with full character set | `CEROUS SALICYLATE` |
| `SUBSTANCE_TYPE` | ISO 11238 type: chemical, structurallyDiverse, protein, mixture, polymer, nucleicAcid, specifiedSubstanceG1 | `chemical` |

**`UNIIs` names file** (per FDA's README): `NAME`, `TYPE` (`of` official, `sys` systematic, `cn` common,
`cd` code, `bn` brand), `UNII`, `Display Name`. **`Legacy UNIIs.txt`**: `Legacy UNII`, `UNII`, `PT` (retired
codes and their replacements).

### 5.10 GSRS substance records — checked (one record)

- **API:** `https://gsrs.ncats.nih.gov/api/v1/substances(<UNII>)?view=full`; search
  `https://gsrs.ncats.nih.gov/api/v1/substances/search?q=root_approvalID:"<UNII>"`
- **Format:** JSON. Richer than the UNII list: every name with its source, every code, and relationships.

| Field | Meaning | Example (atorvastatin calcium) |
|---|---|---|
| `approvalID` | UNII | `48A5M73Z4Q` |
| `uuid`, `version`, `status`, `substanceClass`, `definitionType`, `definitionLevel`, `deprecated`, `created`, `lastEdited` | Record metadata; substance class | `chemical` |
| `names[]` (`name`, `type`, `preferred`, `displayName`, `languages`, `nameJurisdiction`, `nameOrgs`, `stdName`, `domains`, `references`) | All names with their source tag | `ATORVASTATIN CALCIUM [USP MONOGRAPH]` (16 names) |
| `codes[]` (`codeSystem`, `code`, `type`, `url`, `references`) | Codes in other systems: CAS, PubChem, RXCUI, ChEBI, ChEMBL, DrugBank, DailyMed, EPA CompTox, EVMPD, NCI Thesaurus, Merck Index, USAN, RS item number, SMS ID | `CAS 344423-98-9` |
| `relationships[]` (`type`, `relatedSubstance.refPname`, `relatedSubstance.approvalID`, `amount`) | Links to other substances: active moiety, parent ↔ salt/solvate, impurity → parent, racemate ↔ enantiomer | `IMPURITY->PARENT: Desfluoroatorvastatin` |
| `structure` (`formula`, `mwt`, `smiles`, `molfile`, `_inchiKey`, `stereochemistry`, `opticalActivity`, `charge`, `definedStereo`, `stereoCenters`) | Chemical structure | `2C33H34FN2O5.Ca.3H2O`, `1209.39` |
| `moieties[]` | Each component (e.g. the free acid, calcium, water) with its own structure | |
| `properties[]`, `notes[]`, `references[]`, `tags[]`, `modifications` | Physical properties where recorded, notes, sources | |

### 5.11 Paragraph IV certification list — checked

- **Bulk:** Excel `https://www.fda.gov/media/194880/download?attachment` (PDF version `media/166048`), as of
  27 October 2026. Landing page lists the current file.
- **Format:** one sheet; row 1 is a title, row 2 the header. Cells contain line breaks. Dates are mixed text
  (`1/28/2009`) and Excel dates.

| Field | Glossary / meaning | Example |
|---|---|---|
| `DRUG NAME` | Active ingredient(s), free text | `Abacavir Sulfate` |
| `DOSAGE FORM` | Dosage form, plain words | `Tablets` |
| `STRENGTH` | Strength(s) | `300 mg` |
| `RLD/NDA` | Brand name and application number in one cell, no leading zero | `Ziagen⏎20977` |
| `DATE OF SUBMISSION` | Date the first Paragraph IV ANDA was submitted | `1/28/2009` |
| `NUMBER OF ANDAs SUBMITTED` | How many ANDAs with a Paragraph IV certification | `1` |
| `180-DAY STATUS` | 180-day exclusivity status: `Eligible`, `Extinguished`, `Deferred`, `Non-Forfeiture`, or blank (573 rows). A cell can hold several values on separate lines (e.g. `Extinguished⏎Deferred`), with inconsistent spacing and case | `Eligible` |
| `180-DAY DECISION POSTING DATE` | When FDA posted its 180-day decision | `2020-02-11` |
| `DATE OF FIRST APPLICANT APPROVAL` | First applicant's approval date | `2012-06-18` |
| `DATE OF FIRST COMMERCIAL MARKETING BY FTF` | First-to-file applicant's launch date | `2012-06-19` |
| `EXPIRATION DATE OF LAST QUALIFYING PATENT` | Expiry of the last patent that qualified for 180-day exclusivity | `2018-05-14` |

The same page links the **OGD suitability petition tracking reports** (`media/93090`, `media/93097`), not
checked here.

### 5.12 Drug Master File (DMF) list — checked

- **Bulk:** Excel `https://www.fda.gov/media/192069/download?attachment` (3rd quarter 2026, 54 MB). Landing page
  lists the current quarter.
- **Format:** one sheet; row 1 is a title, row 2 the header. The sheet extends to Excel's last row, so stop at the
  first empty `DMF#`.

| Field | Glossary / meaning | Example |
|---|---|---|
| `DMF#` | DMF number | `12647` |
| `STATUS` | `A` active (22,721) · `I` inactive (18,951) | `A` |
| `TYPE` | DMF type: `II` 29,486 · `III` 7,415 · `IV` 3,684 · `V` 588 · `I` 499 | `II` |
| `SUBMIT DATE` | Date filed | `1997-09-08` |
| `HOLDER` | DMF holder (supplier) | `USV PRIVATE LTD` |
| `SUBJECT` | What the file covers, free text | `METFORMIN HCL USP` |

### 5.13 Nitrosamine acceptable intake limits — checked

- **Page:** `https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cder-nitrosamine-impurity-acceptable-intake-limits`
  (content current as of 24 September 2026). No download; the tables are HTML.

| Table | Rows | Fields | Example |
|---|---|---|---|
| Recommended AI limits | 285 | `Nitrosamine Name`, `Source*` (API), `Potency Category`, `Recommended AI Limit` | `N-nitroso-desmethyl-escitalopram`, `Escitalopram`, `1`, `26.5 ng/day` |
| Limits based on a surrogate | 10 | `Nitrosamine Name`, `Source`, `Recommended AI Limit (ng/day)`, `Surrogate`, `Date Added to Table` | `N-nitroso-desmethyl-diltiazem`, `Diltiazem`, `100`, `NNK`, `1/17/2025` |
| Interim limits | 9 | `Nitrosamine Name`, `Source`, `Recommended Interim AI Limit (ng/day)`, `Recommended Interim Control Limit (ppm)`, `Estimated Duration` | `N-nitroso-sertraline`, `Sertraline`, `600 ng/day`, `3 ppm`, `8/1/2027` |
| Implementation timeline | 2 | `Nitrosamine Impurity`, `Performing Risk Assessment`, `Confirmatory Testing`, `Submission of Required Changes` | `Small Molecule Nitrosamines`, `March 31, 2021`, … |
| Analytical methods | 14 | `Drug name (nitrosamine)`, `Method`, `Date Added to Table` | `Rifampin (MNP) and Rifapentine (CPNP)`, `LC-ESI-HRMS …` |
| Revision history | 96 | `Revision`, `Nitrosamine Name`, `Change`, `Date Posted` | `0`, `Original Webpage Posting`, … |

### 5.14 Recalls (enforcement reports) — checked

- **API:** `https://api.fda.gov/drug/enforcement.json` · **Bulk:** `https://download.open.fda.gov/drug/enforcement/drug-enforcement-0001-of-0001.json.zip`

| Field | Meaning (openFDA definition) |
|---|---|
| `address_1` | No definition published by openFDA. |
| `address_2` | No definition published by openFDA. |
| `center_classification_date` | No definition published by openFDA. |
| `city` | The city in which the recalling firm is located. |
| `classification` | Numerical designation (I, II, or III) that is assigned by FDA to a particular product recall that indicates the relative degree of health hazard. Values: Class I = Dangerous or defective products that predictably could cause serious health problems or death.; Class II = Products that might cause a temporary health problem, or pose only a slight threat of a serious nature.; Class III = Products that are unlikely to cause any adverse health reaction, but that violate FDA labeling or manufacturing laws. |
| `code_info` | A list of all lot and/or serial numbers, product numbers, packer or manufacturer numbers, sell or use by dates, etc., which appear on the product or its labeling. |
| `country` | The country in which the recalling firm is located. |
| `distribution_pattern` | General area of initial distribution such as, “Distributors in 6 states: NY, VA, TX, GA, FL and MA; the Virgin Islands; Canada and Japan”. |
| `event_id` | A numerical designation assigned by FDA to a specific recall event used for tracking purposes. |
| `initial_firm_notification` | The method(s) by which the firm initially notified the public or their consignees of a recall. |
| `more_code_info` | No definition published by openFDA. |
| `product_type` | The type of product being recalled. Values: Drugs = The recalled product is a drug product.; Devices = The recalled product is a device product.; Food = The recalled product is a food product. |
| `product_code` | No definition published by openFDA. |
| `product_description` | Brief description of the product being recalled. |
| `product_quantity` | The amount of defective product subject to recall. |
| `reason_for_recall` | Information describing how the product is defective and violates the FD&C Act or related statutes. |
| `recall_initiation_date` | Date that the firm first began notifying the public or their consignees of the recall. |
| `recall_number` | A numerical designation assigned by FDA to a specific recall event used for tracking purposes. |
| `recalling_firm` | The firm that initiates a recall or, in the case of an FDA requested recall or FDA mandated recall, the firm that has primary responsibility for the manufacture and (or) marketing of the product to be recalled. |
| `report_date` | Date that the FDA issued the enforcement report for the product recall. |
| `state` | The U.S. state in which the recalling firm is located. |
| `status` | Values: On-Going = A recall which is currently in progress.; Completed = The recall action reaches the point at which the firm has actually retrieved and impounded all outstanding product that could reasonably be expected to be recovered, or has completed all product corrections.; Terminated = FDA has determined that all reasonable efforts have been made to remove or correct the violative product in accordance with the recall strategy, and proper disposition has been made according to the degree of hazard.; Pending = Actions that have been determined to be recalls, but that remain in the process of being classified. |
| `termination_date` | No definition published by openFDA. |
| `voluntary_mandated` | Describes who initiated the recall. |

Plus the openFDA block ([5.6.1](#561-the-openfda-block)), present only when openFDA could link the recall to a product.

### 5.15 Drug shortages — checked

- **API:** `https://api.fda.gov/drug/shortages.json` · **Bulk:** `https://download.open.fda.gov/drug/shortages/drug-shortages-0001-of-0001.json.zip`

| Field | Meaning (openFDA definition) |
|---|---|
| `package_ndc` | This number, known as the NDC, identifies the labeler, product, and trade package size. |
| `generic_name` | Generic name(s) of the drug product. |
| `proprietary_name` | Brand or trade name of the drug product. |
| `company_name` | Company name that makes this drug product. |
| `contact_info` | Contact information |
| `presentation` | Drug name, form, strength, and NDC number |
| `update_type` | Type of update |
| `availability` | Availability Information |
| `related_info` | Specific availability information for the presentation |
| `related_info_link` | FDA resources and links |
| `resolved_note` | Information related to the resolved status of the presentation |
| `shortage_reason` | Reason for shortage of the presentation |
| `therapeutic_category[]` | Therapeutic category |
| `dosage_form` | The drug’s dosage form. There is no standard, but values may include terms like `tablet` or `solution for injection`. |
| `strength[]` | Drug strength |
| `status` | Presentation shortage status |
| `update_date` | Date of update for the presentation |
| `change_date` | Date of change for the presentation |
| `discontinued_date` | Date the presentation was discontinued |
| `initial_posting_date` | Date the presentation was added to the public website |

Plus the openFDA block ([5.6.1](#561-the-openfda-block)).

### 5.16 FDA guidance documents — index checked, PDFs not parsed

- **Index:** `https://www.fda.gov/files/api/datatables/static/search-for-guidance.json` (the data behind
  `https://www.fda.gov/regulatory-information/search-fda-guidance-documents`). PDFs at
  `https://www.fda.gov/media/<id>/download`.
- **Format:** JSON array, one object per guidance (2,789; 2,382 final, 407 draft; 1,004 from CDER). Several fields
  contain HTML that must be stripped.

| Field | Meaning | Example |
|---|---|---|
| `title` | Title, as an HTML link to the guidance page | `<a href="/regulatory-information/…">…</a>` |
| `field_associated_media_2` | HTML link to the PDF (`/media/<id>/download`) with size | |
| `field_issue_datetime` | Issue date | `07/01/2001` |
| `field_issuing_office_taxonomy` | Issuing office | `Center for Drug Evaluation and Research` |
| `field_center` | FDA centre | `Center for Drug Evaluation and Research` |
| `field_final_guidance_1` | `Final` or `Draft` | `Final` |
| `field_communication_type` | Type (guidance, compliance policy guide, small entity guide…) | `Guidance Document` |
| `field_regulated_product_field` | Product area | `Drugs` |
| `field_topics`, `topics-product`, `term_node_tid`, `field_health_topics` | Topics (e.g. Pharmaceutical Quality, Generic Drugs, ICH-Quality, CMC) | `ICH-Quality` |
| `field_docket_number` | Federal Register docket, as an HTML link | `FDA-2020-D-1954` |
| `open-comment`, `field_comment_close_date` | Whether comments are open, and until when | `No` |
| `changed` | Last change on the website | `2024-10-01 07:00` |

### 5.17 Product-specific guidances (PSG) — documentation

Per FDA's description: a searchable database on `accessdata.fda.gov` and one PDF per product, with a listing
export. Each PSG names the active ingredient, dosage form, route and reference product (application number) and
recommends the BE studies (design, strength, fasting/fed, analytes), BE criteria, waivers for other strengths and
dissolution testing. The withdrawn PSGs list is at `https://www.fda.gov/media/90032/download`. **Field names must
be confirmed against the data** during the night-time access window.

### 5.18 Dissolution Methods Database — documentation

Per FDA's description: one row per product with drug name, dosage form, USP apparatus, speed (rpm), medium,
volume (mL), recommended sampling times and the date the method was added or updated. Web table only; the page
states it was last updated in February 2019. **Field names must be confirmed against the data.**

### 5.19 USPTO patent data — waiting for an organisation account

Joined by patent number from the Orange Book. **Planned for the prototype; an organisation account is being
requested.** Fields will be mapped once the key is available. Both the API and the bulk files of
the USPTO Open Data Portal (which now includes PatentsView) need a USPTO.gov account, a key and, since
18 August 2026, profile details (job title, organisation type and name, intended use). Checked on 2 December
2026: the bulk dataset API returns "Unauthorized" without a key, the old `bulkdata.uspto.gov` host no longer
exists and the old PatentsView download links return 403.

**Until the key is available:** step 2 can use the Orange Book patent data (number, expiry, substance and
product flags, use codes, delisting) with a link to each patent, for example
`https://patents.google.com/patent/US8455524`. Linking is allowed; automated querying of the Google Patents
website is not.

**Alternatives if needed:** Google Patents public data on BigQuery (Google Cloud account, CC BY 4.0) or EPO Open
Patent Services (registration, free up to 4 GB a week). Access terms are in `../data-source-licences-and-access.md`.

**Open question for the SME:** which parts of the patent text matter for step 2 (claims, description, family,
legal status)?

---

## 6. Glossary

Shared concepts across sources. The last column gives the field name each source uses.

### 6.1 Identifiers

| Term | Meaning | Field names by source |
|---|---|---|
| Application number | FDA's number for one application to market a drug. Brand products have NDAs, generics ANDAs, biologics BLAs. | Orange Book `Appl_No` · Drugs@FDA `ApplNo` · SPL `approval/id/@extension` (`NDA020702`) · openFDA `application_number`, `openfda.application_number` · Paragraph IV `RLD/NDA` (with brand name, no leading zero) |
| Application type | NDA (new drug application, usually the brand), ANDA (abbreviated NDA, a generic), BLA (biologics licence application). | Orange Book `Appl_Type` (`N`/`A`) · Drugs@FDA `ApplType` · openFDA `marketing_category` |
| Product number | Identifies one strength or version within an application. Meaningful only with the application number. | Orange Book `Product_No` · Drugs@FDA `ProductNo` |
| UNII | Unique Ingredient Identifier: FDA's code for one substance, active or inactive, independent of its name. | SPL `ingredientSubstance/code` · IID `UNII` · UNII list `UNII` · GSRS `approvalID` · openFDA `openfda.unii` |
| NDC (National Drug Code) | Code for a marketed drug: labeler-product (product NDC) or labeler-product-package (package NDC). | SPL `manufacturedProduct/code`, package `code` · openFDA `product_ndc`, `package_ndc`, `openfda.product_ndc`, `openfda.package_ndc` |
| SPL set ID | Identifies one label across all its versions. | SPL `setId` · openFDA `set_id`, `openfda.spl_set_id` · DailyMed files `SETID` |
| SPL document ID | Identifies one version of a label. | SPL `document/id` · openFDA `id`, `spl_id`, `openfda.spl_id` |
| SPL version | Version number of a label. | SPL `versionNumber` · openFDA `version` · DailyMed files `SPL_VERSION` |
| RXCUI | RxNorm concept identifier (NLM's drug vocabulary). | UNII list `RXCUI` · `rxnorm_mappings.txt` `RXCUI` · openFDA `openfda.rxcui` |
| CAS number | Chemical Abstracts Service registry number. | UNII list `RN` · IID `CAS_NUMBER` (no dashes) · GSRS `codes` (CAS) |
| PubChem CID | PubChem compound identifier. | UNII list `PUBCHEM` · GSRS `codes` (PUBCHEM) |
| InChIKey, SMILES | Text representations of a chemical structure. | UNII list `INCHIKEY`, `SMILES` · GSRS `structure` |
| Patent number | US patent number. | Orange Book `Patent_No` |
| DMF number | Number of a Drug Master File. | DMF list `DMF#` |
| Recall number / event ID | FDA's identifiers for a recall and the recall event. | Recalls `recall_number`, `event_id` |
| Docket number | Federal Register docket for a guidance. | Guidance `field_docket_number` |
| NUI | Identifier in the NDF-RT drug terminology (pharmacologic classes). | openFDA `openfda.nui` |
| UPC | Universal Product Code (retail barcode). | openFDA `openfda.upc` |

### 6.2 Product and approval

| Term | Meaning | Field names by source |
|---|---|---|
| Reference listed drug (RLD) | The approved product a generic is compared with. FDA designates it. | Orange Book `RLD` · Drugs@FDA `ReferenceDrug` · openFDA Orange Book `reference_listed_drug` |
| Reference standard (RS) | The product FDA selects as the comparator for in-vivo BE studies; usually the RLD, but can differ if the RLD is discontinued. | Orange Book `RS` · Drugs@FDA `ReferenceStandard` |
| Therapeutic equivalence (TE) code | FDA's rating of whether a product is substitutable for its reference. Codes starting with `A` are equivalent (e.g. `AB` equivalence shown by a BE study); `B` codes are not considered equivalent. | Orange Book `TE_Code` · Drugs@FDA `TECode` |
| Active ingredient | The substance that produces the effect, as listed (often a salt). | Orange Book `Ingredient` · Drugs@FDA `ActiveIngredient` · SPL `ingredient` with active class code · openFDA `active_ingredients.name`, `openfda.substance_name` · Paragraph IV `DRUG NAME` |
| Active moiety | The part of the molecule responsible for the effect, without the salt or ester. Basis for NCE exclusivity. | SPL `activeMoiety` · GSRS relationship `ACTIVE MOIETY` |
| Inactive ingredient (excipient) | Any ingredient other than the active one (fillers, binders, coatings…). | SPL ingredient `classCode = IACT` · IID `INGREDIENT_NAME` · openFDA label `inactive_ingredient` (text) |
| Strength | Amount of active ingredient per unit (tablet, mL…). Free text in most sources. | Orange Book `Strength` · Drugs@FDA `Strength` · SPL `quantity` · openFDA `active_ingredients.strength` · Paragraph IV `STRENGTH` |
| Dosage form | Physical form (tablet, film-coated tablet, capsule, solution…). Wording differs by source. | Orange Book `DF;Route` (before `;`) · Drugs@FDA `Form` · SPL `formCode` · IID `DOSAGE_FORM` · openFDA `dosage_form` · Paragraph IV `DOSAGE FORM` (`Tablets`) |
| Route | How the drug is given (oral, topical, intravenous…). | Orange Book `DF;Route` (after `;`) · SPL `routeCode` · IID `ROUTE` · openFDA `route` |
| Marketing status | Whether the product is sold, and how: prescription, OTC, discontinued, tentative approval. | Orange Book `Type` (`RX`/`OTC`/`DISCN`) · Drugs@FDA `MarketingStatusID` · openFDA `marketing_category`, `marketing_end_date` |
| Applicant / sponsor / labeler / holder | The company: applicant (owns the application), labeler (puts its name on the label), holder (owns a DMF). | Orange Book `Applicant`, `Applicant_Full_Name` · Drugs@FDA `SponsorName` · openFDA `labeler_name`, `openfda.manufacturer_name` · DMF `HOLDER` |
| Brand / generic name | Proprietary name and non-proprietary name. | Orange Book `Trade_Name` · Drugs@FDA `DrugName` · openFDA `brand_name`, `generic_name` |
| Approval date | Date FDA approved the product. | Orange Book `Approval_Date` · Drugs@FDA `SubmissionStatusDate` of the `ORIG` submission |
| Submission | A filing within an application: the original (`ORIG`) or a supplement (`SUPPL`) changing it later. | Drugs@FDA `SubmissionType`, `SubmissionNo` |
| Submission status | `AP` approved · `TA` tentative approval (approvable but blocked, e.g. by patents) · `CR` complete response (not approved). | Drugs@FDA `SubmissionStatus` |
| Submission class | What an original application was (chemical types 1–10: e.g. `TYPE 1` new molecular entity, `TYPE 3` new dosage form, `TYPE 5` new formulation or manufacturer) or what a supplement changed (`BIOEQUIV`, `EFFICACY`, `LABELING`, `MANUF (CMC)`). | Drugs@FDA `SubmissionClassCodeID` → `SubmissionClass_Lookup` |
| Action type | Detailed category of a supplement, e.g. `Manufacturing (CMC)-Formulation`, `Manufacturing (CMC)-New Strength`, `Efficacy-New Indication`, `Labeling-Package Insert`. | Drugs@FDA `ActionTypes_LookupID` → `ActionTypes_Lookup` |
| Review priority | Standard or priority review. | Drugs@FDA `ReviewPriority` |
| Orphan | Submission for a drug with orphan designation (rare disease). | Drugs@FDA `SubmissionPropertyTypeCode` |
| Drugs@FDA document type | Letter, label, review, summary review, medication guide, REMS, pediatric reviews and others (62 types). | Drugs@FDA `ApplicationDocsTypeID` → `ApplicationsDocsType_Lookup` |
| Pharmacologic class | FDA's established pharmacologic class (EPC), mechanism of action (MoA), physiologic effect (PE) and chemical structure (CS). | openFDA `pharm_class`, `openfda.pharm_class_epc/moa/pe/cs` · DailyMed `pharmacologic_class_mappings.txt` |

### 6.3 Patents and exclusivity

| Term | Meaning | Field names by source |
|---|---|---|
| Listed patent | A patent the brand company has listed for its product in the Orange Book. Generics must address each one. | Orange Book `patent.txt` |
| Patent expiry date | When the patent expires, including any extension already granted. | Orange Book `Patent_Expire_Date_Text` |
| Drug substance patent | The patent claims the active ingredient itself. | Orange Book `Drug_Substance_Flag` |
| Drug product patent | The patent claims the formulation or product (composition). | Orange Book `Drug_Product_Flag` |
| Patent use code | Code for the approved method of use a method-of-use patent covers (e.g. one indication). Descriptions are in FDA's use-code list, not in the data file. A generic may leave that use off its label ("section viii statement") instead of challenging the patent. | Orange Book `Patent_Use_Code` |
| Delist flag | The brand company has asked FDA to remove the patent. | Orange Book `Delist_Flag` |
| Patent submission date | When the patent was submitted for listing. Affects whether a challenge can trigger a 30-month stay. | Orange Book `Submission_Date` |
| Exclusivity | A period of marketing protection granted by FDA, separate from patents, during which certain generics cannot be approved. Codes include `NCE` (new chemical entity), `ODE-…` (orphan drug), `PED` (pediatric, adds six months), `NP` (new product), `I-…` (new indication), `D-…` (new dosing); the full list is in FDA's exclusivity code list. | Orange Book `Exclusivity_Code`, `Exclusivity_Date` |
| Paragraph IV certification | A generic applicant's statement that a listed patent is invalid or will not be infringed. | Paragraph IV list (all fields) |
| 180-day exclusivity | Six months of protection for the first applicant(s) to file a Paragraph IV certification; can be forfeited. | Paragraph IV `180-DAY STATUS`, `180-DAY DECISION POSTING DATE` |
| First applicant / first-to-file (FTF) | The applicant(s) that filed the first substantially complete Paragraph IV ANDA. | Paragraph IV `DATE OF FIRST APPLICANT APPROVAL`, `DATE OF FIRST COMMERCIAL MARKETING BY FTF` |
| Last qualifying patent | The last patent that qualified for 180-day exclusivity. | Paragraph IV `EXPIRATION DATE OF LAST QUALIFYING PATENT` |

### 6.4 Excipients and substances

| Term | Meaning | Field names by source |
|---|---|---|
| Maximum potency per unit dose | Largest amount of an excipient FDA has accepted in one dosage unit (e.g. one tablet) for that route and dosage form. | IID `POTENCY_AMOUNT`, `POTENCY_UNIT` |
| Maximum daily exposure (MDE) | Largest total daily amount of an excipient FDA has accepted for that route and dosage form, based on the maximum daily dose of the product. | IID `MAXIMUM_DAILY_EXPOSURE`, `MAXIMUM_DAILY_EXPOSURE_UNIT` |
| Substance class / type | Kind of substance: chemical, protein, polymer, mixture, structurally diverse (natural products)… | GSRS `substanceClass` · UNII list `SUBSTANCE_TYPE` |
| Ingredient type | Intended role of a UNII: ingredient substance, ionic moiety, specified substance, unspecified ingredient, molecular fragment. | UNII list `INGREDIENT_TYPE` |
| Substance relationship | Link between substances: salt ↔ parent, active moiety, impurity → parent, enantiomer. | GSRS `relationships` |
| Drug Master File (DMF) | Confidential file a supplier submits to FDA about a material, so applicants can reference it without seeing it. Type II = drug substance, intermediate or material used in their manufacture; Type III = packaging; Type IV = excipient, colorant, flavour; Type V = FDA-accepted reference information; Type I = manufacturing site (no longer accepted). | DMF list `TYPE`, `STATUS`, `HOLDER`, `SUBJECT` |

### 6.5 Labels

| Term | Meaning | Field names by source |
|---|---|---|
| Structured Product Labeling (SPL) | The XML standard FDA uses for labels and listings. | DailyMed XML |
| Ingredient class code | Role of an ingredient in SPL: `ACTIB` active (strength expressed as the substance), `ACTIM` active (strength expressed as the active moiety), `ACTIR` active (strength expressed as a reference substance), `IACT` inactive. | SPL `ingredient/@classCode` |
| SPL characteristics | Physical description of a solid dose: colour, shape, size (mm), score (number of score lines; 1 = none), imprint. | SPL `SPLCOLOR`, `SPLSHAPE`, `SPLSIZE`, `SPLSCORE`, `SPLIMPRINT` |
| Label section | A part of the label coded with LOINC (Description, Clinical Pharmacology, How Supplied…). | SPL `section/code` · openFDA label fields (section 5.6) |

### 6.6 Safety and market signals

| Term | Meaning | Field names by source |
|---|---|---|
| Nitrosamine / NDSRI | Nitrosamine impurities; NDSRIs (nitrosamine drug substance-related impurities) form from the API itself. | Nitrosamine table `Nitrosamine Name`, `Source` |
| Acceptable intake (AI) limit | Daily intake FDA considers acceptable for a nitrosamine (ng/day). | Nitrosamine table `Recommended AI Limit` |
| Potency category | Category 1 (most potent) to 5 under FDA's Carcinogenic Potency Categorization Approach (CPCA), which sets the default AI limit. | Nitrosamine table `Potency Category` |
| Interim limit | Temporary AI and control limit (ppm) while a product is brought into line. | Nitrosamine interim table |
| Recall classification | Class I (serious harm or death likely), Class II (temporary or reversible harm), Class III (unlikely to cause harm). Counts: Class II 14,712 · Class I 1,764 · Class III 1,725. | Recalls `classification` |
| Recall status | `Ongoing` (2,932), `Completed` (425), `Terminated` (14,845). openFDA's definition spells the first `On-Going`; the data uses `Ongoing`. | Recalls `status` |
| Shortage status | `Current` (1,116), `To Be Discontinued` (400), `Resolved` (59). | Shortages `status`, `availability`, `shortage_reason` |

### 6.7 Guidance

| Term | Meaning | Field names by source |
|---|---|---|
| Final / draft guidance | Final guidance reflects FDA's current thinking; draft guidance is published for comment. Neither is binding. | Guidance `field_final_guidance_1` |
| Product-specific guidance (PSG) | FDA's recommendations for developing a generic of one specific product. | PSG database |
| Communication type | Kind of document: guidance, compliance policy guide (CPG), small entity compliance guide… | Guidance `field_communication_type` |

---

## 7. Data problems to handle

| Problem | Where | Handling |
|---|---|---|
| openFDA Orange Book drops data | openFDA `orangebook` | One use code kept per patent (33% of patent–use pairs lost) and repeated exclusivity codes collapsed. Load FDA's ZIP; use openFDA only as a cross-check. |
| Leading zeros | Application and product numbers | Store as text. Spreadsheets and the Paragraph IV list drop them. |
| Application number formats | Orange Book `020702`, openFDA/SPL `NDA020702`, Paragraph IV `Lipitor⏎20702` | Normalise to type + six digits before joining. |
| Dosage-form wording differs | `TABLET;ORAL`, `TABLET, FILM COATED`, `Tablets`, 20+ IID tablet types | Build one dosage-form vocabulary with a mapping from each source's wording. |
| Two kinds of IID limit | IID | Each oral row has either a per-unit or a daily maximum, never both. Rules must handle both. |
| Labels give no excipient amounts | DailyMed SPL | Excipient amounts come from review PDFs (when published) or the generic's own formula. |
| Grade mismatches | SPL vs IID | Labels may use "unspecified" UNIIs (e.g. polyethylene glycol) while the IID lists grades; fall back to name and confirm. |
| Names are not identities | DMF list, nitrosamine table, Paragraph IV, Dissolution DB | Resolve names through UNII/GSRS synonyms; show every name match for confirmation. |
| Mixed date formats | Orange Book (`Apr 18, 2027`), Drugs@FDA (`YYYY-MM-DD 00:00:00`), Paragraph IV (mixed), openFDA (`YYYYMMDD`) | Parse to dates; keep the original text. |
| Padded text | Drugs@FDA `SubmissionType` | Trim. |
| HTML in fields | Guidance index | Strip tags; extract links. |
| Spreadsheet quirks | DMF list (title row; sheet runs to the last Excel row), Paragraph IV (title row, line breaks in cells) | Start at the header row; stop at the first empty key. |
| Moving links | IID quarterly file, Paragraph IV and DMF lists | Read the current link from the landing page each time. |
| Different update rhythms | Daily (Drugs@FDA, DailyMed, NDC) to quarterly (IID, DMF); Dissolution DB last updated 2019 | Record the release date of every load and show "data as of" with every finding. |
| Night-only access | `accessdata.fda.gov` (PSG, Dissolution DB, Drugs@FDA PDFs, IID search) | Fetch between 11 pm and 5 am US Eastern, 30 s between requests, at most two at a time. |

---

## 8. Not yet checked

- **Product-specific guidance database and PDFs** and the **Dissolution Methods Database**: field names from
  documentation; to be checked in the night-time window.
- **Content of PDFs** (Drugs@FDA reviews, PSGs, guidance documents): only the indexes were checked.
- **NDC Directory text files** (`ndctext.zip`) on `accessdata.fda.gov`: openFDA's NDC data was checked instead.
- **OGD suitability petition reports** and **first generic approvals** (FDA's page has moved).
- **USPTO** fields: to be mapped once the organisation account and key are set up (see 5.19).
- **Exclusivity and patent use code lists**: published by FDA outside the data files; to be located and loaded
  as lookup tables.
