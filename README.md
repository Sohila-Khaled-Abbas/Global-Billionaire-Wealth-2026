<div align="center">

# ⚡️ Global Billionaire Wealth to GDP (2026)

### *High-Performance Macroeconomic Analytics & Capital Concentration Intelligence*

<p align="center">
  <a href="powerbi/Global_Billionaire_Wealth_2026.pbip">
    <img src="https://img.shields.io/badge/Power%20BI-PBIP%20Developer%20Mode-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" alt="Power BI Developer Mode" />
  </a>
  <a href="powerbi/Global_Billionaire_Wealth_2026.SemanticModel/">
    <img src="https://img.shields.io/badge/Semantic%20Model-TMDL%20Tabular-0078D4?style=for-the-badge&logo=microsoft&logoColor=white" alt="TMDL Semantic Model" />
  </a>
  <a href="docs/business_questions.md">
    <img src="https://img.shields.io/badge/DAX-Dimensional%20Analytics-005A9E?style=for-the-badge&logo=analogue&logoColor=white" alt="DAX Analytics" />
  </a>
  <a href=".github/workflows/ci.yml">
    <img src="https://img.shields.io/badge/CI-Automated%20Audit%20Passing-10B981?style=for-the-badge&logo=githubactions&logoColor=white" alt="CI Status" />
  </a>
  <a href="https://www.kaggle.com/datasets/kanchana1990/global-billionaire-wealth-to-gdp-2026/data">
    <img src="https://img.shields.io/badge/Kaggle-Dataset%20kanchana1990-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle Dataset" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-6366F1?style=for-the-badge" alt="MIT License" />
  </a>
</p>

<p align="center">
  <b>An enterprise-grade Power BI dimensional model (PBIP / TMDL) evaluating $19.64 Trillion in private wealth across 3,384 fortunes and 80 sovereign economies.</b>
</p>

</div>

---

## ⚡️ At a Glance

<div align="center">

| 💰 Cumulative Wealth | 👥 Total Fortunes | 🌍 Sovereign States | 🚀 Self-Made Ratio | 💻 Dominant Sector | 🏛 Top Sovereign Concentration |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$19.64T** | **3,384** | **80** | **66.6%** | **Technology ($4.75T)** | **USA (29.0% GDP)** |

</div>

Global Capital Distribution by Top 5 Economic Powers
────────────────────────────────────────────────────────────────────────────────
🇺🇸 United States │ ████████████████████████████████████████  $8.34T  (978 Titans)
🇨🇳 China         │ ██████████                                $2.13T  (528 Titans)
🇮🇳 India         │ █████                                     $0.99T  (225 Titans)
🇩🇪 Germany       │ █████                                     $0.99T  (212 Titans)
🇷🇺 Russia        │ ███                                       $0.65T  (149 Titans)
────────────────────────────────────────────────────────────────────────────────

---

## 🧭 Navigation

- [Executive Summary](#-executive-summary)
- [Dimensional Semantic Model & Schema](#-dimensional-semantic-model--schema)
- [Data Pipeline & Normalization Architecture](#-data-pipeline--normalization-architecture)
- [Power Query Engineering & QA Audit Framework](#-power-query-engineering--qa-audit-framework)
- [Macroeconomic Concentration Framework](#-macroeconomic-concentration-framework)
- [DAX Measure Intelligence](#-dax-measure-intelligence)
- [Repository Map](#-repository-map)
- [Quickstart & Reproduction](#-quickstart--reproduction)
- [Documentation Suite](#-documentation-suite)
- [Data Source & Attribution](#-data-source--attribution)

---

## 🎯 Executive Summary

The **Global Billionaire Wealth to GDP (2026)** analytics suite provides an executive-ready, data-engineered exploration into ultra-high-net-worth capital concentration. By marrying individual net worth figures from Forbes Real-Time disclosures with macroeconomic output metrics from the World Bank, the model measures national financial exposure, industrial hegemony, and the velocity of wealth generation.

> [!NOTE]
> **Macroeconomic Lens**: Comparing total billionaire wealth (a cumulative capital *stock*) against annual nominal GDP (an annual economic *flow*) establishes a standardized yardstick to quantify oligarchic concentration, tax jurisdiction migration, and national wealth inequality.

### 💡 High-Impact Takeaways

1. **The American Wealth Hegemony**: The United States accounts for **42.5%** of all global billionaire net worth ($8.34 Trillion across 978 individuals), equivalent to **29.0%** of total US GDP.
2. **The Tech Value Engine**: Technology generates **$4.75 Trillion** across 468 individuals—averaging **$10.16 Billion** per billionaire, eclipsing all traditional sectors in compounding velocity.
3. **The Self-Made Paradigm**: **66.6%** of worldwide billionaires built their fortunes from scratch. In China, that number reaches an extraordinary **97.2%**, contrasting starkly with legacy family dynasties in Germany (**26.9%** self-made) and France (**46.3%** self-made).
4. **Sovereign Outliers**: Jurisdictions offering citizenship-by-investment or financial safe-havens show wealth-to-GDP ratios exceeding 100%: **St. Kitts & Nevis (860.7%)**, **Eswatini (362.6%)**, **Cyprus (148.7%)**, **Belize (114.8%)**, and **Hong Kong SAR (103.9%)**.

---

## 🏛 Dimensional Semantic Model & Schema

The Power BI Semantic Model implements a star/snowflake dimensional model authored in TMDL. The architecture separates clean descriptive dimensions (DimCountry, DimIndustry) from granular individual and national facts (FactBillionaire, FactCountrySnapshot).

<div align="center">

### 📊 Relational Entity-Relationship Diagram (ERD)

<p align="center">
  <img src="assets/erd-diagram.png" alt="Relational Semantic Model ERD" width="820" />
</p>

### 📐 High-Level Dimensional Architecture

<p align="center">
  <img src="assets/datamodeling-diagram.png" alt="Dimensional Modeling Overview" width="550" />
</p>

</div>

### 🧩 Table Catalog & Dimensional Schema

| Table Name | Role | Grain / Identifier | Foreign Keys | Columns | Record Count | Description & Key Attributes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`DimCountry`** | Conformed Dimension | iso3 | — | 5 | 80 | Standardized sovereign entities (iso3, country, wb_country_name), enriched with composite display labels (country_display_label) and cross-system alignment flags (country_name_alignment). |
| **`DimIndustry`** | Natural Dimension | industry | — | 1 | 18 | Standardized global economic industry classifications deduplicated and cleaned via fn_CleanText. |
| **`FactBillionaire`** | Individual Fact | One row per billionaire; forbes_uri + snapshot_date is unique in this snapshot (rank is not unique) | iso3 (Many-to-1) | 25 | 3,384 | Granular micro fortunes with net worth, demographics, geography, self-made classification, Forbes portrait image_url (442 portraits; shared placeholder URLs nulled), plus derived cohorts: wealth_tier ($100B+ down to Below $1B with sort key), age_band (7 demographic brackets plus undisclosed), and self_made_label. A hidden country display copy supports the requested Country > State > City hierarchy. |
| **`FactCountrySnapshot`** | Macro Fact | iso3 | iso3 (Many-to-1) | 25 | 80 | Macroeconomic sovereign metrics: GDP, population, total wealth, mean/median wealth, density, dominance scores, plus derived attributes: gdp_vintage_status, wealth_gdp_comparison ($\ge 100\%$), and wealth_concentration_sort. |
| **`_Measures`** | Measure Container | — | — | — | — | Measure-only table with 62 documented DAX measures in Core, Concentration, Demographics, Industry, and Data Quality folders, including targets, variances, and status indicators, plus 7 report-shell measures (HTML/CSS and logo) in the `HTML Visuals` and `Metadata` folders (69 in total). |

#### 🔗 Model Relationships & Cardinality
- **`FactBillionaire` $\to$ `DimCountry`**: Many-to-One (* : 1) single-directional relationship on iso3.
- **`FactCountrySnapshot` $\to$ `DimCountry`**: Many-to-One (* : 1) single-directional relationship on iso3; country filters flow from the dimension to the macro fact.

The fact tables retain separate grains: individual fortunes in FactBillionaire and one country snapshot per iso3 in FactCountrySnapshot.

### Data sources and refresh

The model reads its three repo-hosted CSVs (`data/raw/billionaire_individual_2026.csv`, `data/raw/billionaire_country_aggregate_2026.csv`, `data/enriched/forbes_images.csv`) directly from GitHub with `Web.Contents` (fixed base URL `https://raw.githubusercontent.com` plus a `RelativePath`). There are no local file paths and no `File.Contents` calls on `main`, so refresh works in Power BI Desktop and in the Power BI Service without a gateway.

| Parameter | Default | Purpose |
| :--- | :--- | :--- |
| `p_GitHubRef` | `main` | Git ref (branch, tag or commit) the CSVs are read from. Point it at a tag or commit to refresh against a frozen version of the data. |
| `p_SnapshotDate` | `2026-04-10` | Snapshot date stamped on the facts. |

**Failure behavior.** An HTTP error (for example a 404 for a wrong ref or a missing file) makes the refresh fail loudly. Nothing is silently loaded as empty data.

**Credentials and privacy levels.** In Desktop open File > Options and settings > Data source settings, select `https://raw.githubusercontent.com`, choose Edit Permissions, then set Credentials to Anonymous and Privacy Level to Public. In the Service set the same (Anonymous, Public) in the semantic model's data source credentials. This stops a `Formula.Firewall` error when the staged image lookup is merged into `FactBillionaire`.

**Local development.** A Local mode (`p_SourceMode`, `p_DataFolderPath`, `p_EnrichedFolderPath`) is kept off `main`, on a dev branch, so the published model has no local file dependency. See `docs/dev-local-source-switch.md` for the queries to apply on that branch. Do not merge it into `main`.

---

## ⚙️ Data Pipeline & Normalization Architecture

To ensure high data integrity and prevent many-to-many Cartesian explosion, the data pipeline implements dedicated normalization bridges:

<div align="center">

### 🔀 Multi-Industry Parsing & Normalization Pipeline

<p align="center">
  <img src="assets/industry-diagram.png" alt="Industry Bridge & Normalization Flow" width="380" />
</p>

### 🛡 Country Key & Referential Integrity Verification

<p align="center">
  <img src="assets/relationships-diagram.png" alt="Country Key ISO3 Validation Flow" width="650" />
</p>

</div>

---

## 🔍 Power Query Engineering & QA Audit Framework

The Power BI project incorporates a structured Power Query ETL pipeline authored across 9 organized query groups with 88 named expressions. Only the four dimension/fact tables are partitioned and loaded; staging, intermediate, QA, archive, and remote-source expressions remain unloaded:

- **`00_Parameters & Functions`**:
  - Dynamic parameters: p_GitHubRef (main) and p_SnapshotDate (2026-04-10).
  - Production M function library: fn_CleanText (whitespace trimming & non-printable character removal), fn_NormalizeISO3 (null-safe 3-character uppercase ISO standardization), fn_SafeDivide (division-by-zero protection), fn_StandardizeCountry, and fn_ParseIndustries.
- **`01_Source`**: Web-only CSV connectors (src_BillionaireIndividual, src_BillionaireCountry, src_ForbesImages), each the single read point for its file, plus src_SourceFreshness (row count, latest scrape timestamp, git ref and UTC load time per source; load disabled) and the Forbes live/index and ISO connectors used only by QA.
- **`02_Staging`**: Type-coerced, null-sanitized staging queries enforcing strict schema contracts (stg_BillionaireIndividual, stg_BillionaireCountry).
- **`03_Transformations`**: Industry bridge table generation and deduplicated industry lookup (int_BillionaireIndustryBridge, int_IndustryLookup).
- **`04_DataModel`**: Production dimensions (DimCountry, DimIndustry) and facts (FactBillionaire, FactCountrySnapshot).
- **`05_QA & Reconciliation`**: Automated continuous audit suite:
  - tmp_SourceSchemaContract: Schema invariant checks ensuring column names and types match specifications.
  - tmp_SnapshotProvenanceValidation & tmp_SnapshotProvenanceDetail: Cross-table snapshot date and timestamp verification.
  - tmp_GDPVintageExceptionDetail: Audits historical reference years, explicitly documenting Liechtenstein 2022 GDP observation.
  - tmp_FinalFactGrainValidation: Checks unique forbes_uri + snapshot_date and iso3 + snapshot_date composite keys; rank ties are valid source data.
  - tmp_FunctionLibraryValidation: Automated test harness for M transformation functions.
  - tmp_DimCountryEnrichmentValidation: Audits composite display labels and nomenclature alignment flags.
  - tmp_GalaxyFactReconciliation & qa_CountryReconciliation: Verifies 100% referential integrity and exact balance sheet parity ($19.64 Trillion exact match across micro and macro grains).
  - qa_ReconciliationGate: Compares the staged individual and country sources to the validated April 2026 baseline (3,384 fortunes, 80 countries, USD 19,639,549,736,000). Reports `ETL ERROR` when the two sources disagree with each other, `DATA CHANGE: old -> new` when they agree but differ from the baseline, otherwise `OK`. Load disabled; inspect in Power Query.
- **`99_Archive`**: Legacy connectors and staging archive queries.

The Forbes live/index and ISO web queries are not upstream of the four loaded tables. A model refresh therefore does not depend on network availability for those QA-only expressions; manually refreshing a remote QA query still requires network access.

---

## 🌐 Macroeconomic Concentration Framework

Sovereign states are categorized across five distinct wealth-to-GDP tiers, illustrating contrasting economic models and fiscal exposure:

<div align="center">

| Tier Classification | Wealth-to-GDP % | Sovereign Count | Representative Jurisdictions | Economic Characteristics |
| :--- | :---: | :---: | :--- | :--- |
| 🚨 **Extreme** | $\ge 40\%$ | 9 | St. Kitts & Nevis (860.7%), Cyprus (148.7%), HK (103.9%), Israel (42.4%) | Capital sanctuaries, financial hubs, and citizenship-by-investment states. |
| 🔥 **Very High** | $20\%\text{ to }<40\%$ | 12 | United States (29.0%), Russia (30.1%), India (25.3%), Germany (21.0%) | Major industrial superpowers with massive domestic billionaire conglomerates. |
| ⚡️ **High** | $10\%\text{ to }<20\%$ | 21 | China (11.4%), France (18.7%), Canada (19.8%), Brazil (12.1%) | Diversified large economies with balanced corporate distributions. |
| 🌿 **Moderate** | $3\%\text{ to }<10\%$ | 29 | United Kingdom (7.3%), Japan (5.4%), South Korea (8.7%), Turkey (8.4%) | Advanced OECD economies with distributed corporate equity ownership. |
| 💧 **Low** | $< 3\%$ | 9 | Netherlands (2.9%), Saudi Arabia (2.1%), Poland (1.6%), South Africa (1.9%) | Resource economies with sovereign wealth funds or emerging corporate sectors. |

</div>

---

## 🧠 DAX Measure Intelligence

Key analytical formulas implemented in the semantic layer:

### 1. Total Filtered Billionaire Count
```dax
Billionaire Count =
COUNTROWS(FactBillionaire)
```

### 2. Cumulative Billionaire Net Worth ($ USD)
```dax
Total Billionaire Wealth USD =
SUM(FactBillionaire[net_worth_usd])
```

### 3. Weighted Wealth-to-GDP Concentration Ratio
```dax
Wealth to GDP % =
VAR CountryKeys = VALUES(FactBillionaire[iso3])
VAR SelectedGDP =
    SUMX(
        CountryKeys,
        VAR CountryISO3 = FactBillionaire[iso3]
        RETURN
            CALCULATE(
                MAX(FactCountrySnapshot[gdp_usd]),
                TREATAS({CountryISO3}, DimCountry[iso3])
            )
    )
RETURN
    DIVIDE([Total Billionaire Wealth USD], SelectedGDP, BLANK())
```

### 4. Self-Made Entrepreneurial Share
```dax
Self-Made Ratio % =
DIVIDE(
    CALCULATE([Billionaire Count], FactBillionaire[self_made] = TRUE()),
    [Billionaire Count],
    BLANK()
)
```

The measure returns a ratio (0–1) and uses a percentage format string; it does not multiply the stored value by 100.

### 5. Weighted Billionaire Density
```dax
Billionaires Per Million Pop =
VAR CountryKeys = VALUES(FactBillionaire[iso3])
VAR SelectedPopulation =
    SUMX(
        CountryKeys,
        VAR CountryISO3 = FactBillionaire[iso3]
        RETURN
            CALCULATE(
                MAX(FactCountrySnapshot[population]),
                TREATAS({CountryISO3}, DimCountry[iso3])
            )
    )
RETURN
    DIVIDE([Billionaire Count] * 1000000, SelectedPopulation, BLANK())
```

The full measure catalog and descriptions are stored in _Measures; the top-ten share respects current country, industry, and wealth-tier filters.
Top Country Share % measures the top country's share of selected global billionaire wealth (USA snapshot benchmark: 42.5%), distinct from the USA wealth-to-GDP ratio (29.0%). The 10% wealth-to-GDP benchmark is the Moderate/High tier boundary, not a target for growth.

`Wealth to GDP %` is only meaningful at global and country grain. It returns BLANK whenever any `FactBillionaire` attribute other than country or `iso3` is filtered (industry, wealth tier, age band, gender, self-made, state, city), because a slice of wealth divided by whole-country GDP is not a valid ratio; its Status measure is BLANK in the same contexts. `Rank by Industry` returns BLANK on total rows (exactly one industry must be in context). `Sector Dominance %` is only meaningful at total or slicer-selection level, and `Top Country Share %` is relative to the current selection (100% when a single country is selected).

---

## 📂 Repository Map

Global-Billionaire-Wealth-2026/
├── .github/                                # GitHub automation & templates
│   ├── ISSUE_TEMPLATE/                     # Structured issue templates
│   │   ├── bug_report.md                   # Bug reporting form
│   │   ├── config.yml                      # Template links configuration
│   │   ├── data_inquiry.md                 # Methodology inquiries
│   │   └── feature_request.md              # New feature proposals
│   ├── workflows/                          # GitHub Actions CI
│   │   └── ci.yml                          # Automated data integrity & model test
│   └── pull_request_template.md            # PR review checklist
├── assets/                                 # Architectural & schema diagram renders
│   ├── forbes_logo.svg                     # Forbes brand logo (report header)
│   ├── icons/                              # Solid nav icons (default/active pairs, no stroke)
│   ├── datamodeling-diagram.png            # Dimensional model layout (Dim -> Fact)
│   ├── erd-diagram.png                     # Full semantic entity-relationship diagram
│   ├── industry-diagram.png                # Industry normalization bridge flow
│   ├── mermaid-diagram.png                 # Canonical ERD schema capture
│   └── relationships-diagram.png           # Country key validation & reconciliation
├── data/                                   # Data assets
│   ├── raw/                                # Raw immutable datasets
│   │   ├── billionaire_country_aggregate_2026.csv  # 80 countries aggregate data
│   │   └── billionaire_individual_2026.csv         # 3,384 individuals data
│   └── enriched/                           # Derived datasets
│       └── forbes_images.csv               # 453 Forbes portrait URLs (11 placeholders nulled)
├── docs/                                   # Deep documentation suite
│   ├── business_questions.md               # 8+ macroeconomic research questions
│   ├── changelog_etl_and_measures.md       # ETL & measure changelog with verification table
│   ├── data_dictionary.md                  # Complete dimensional schema dictionary
│   ├── data_quality_log.md                 # Audit logs & Power Query QA checks
│   ├── dev-local-source-switch.md          # Local-mode recipe (dev branch only, never merge)
│   └── methodology_and_limitations.md      # Valuation & macro limitations
├── exports/                                # Presentation exports & captures
│   ├── published_assets/                   # PDF/PPT deck outputs
│   ├── report_screenshots/                 # Power BI canvas captures
│   └── README.md                           # Exports folder manifest & guidelines
├── powerbi/                                # Power BI Project (PBIP Developer Mode)
│   ├── Global_Billionaire_Wealth_2026.pbip # Main project launchpad
│   ├── Global_Billionaire_Wealth_2026.Report/       # Visual page definitions & layout
│   └── Global_Billionaire_Wealth_2026.SemanticModel/ # TMDL tabular model & schemas
│       └── definition/
│           ├── tables/                     # DimCountry, DimIndustry, FactBillionaire, etc.
│           ├── database.tmdl
│           ├── expressions.tmdl            # Staging, QA & transformation M-queries
│           ├── model.tmdl                  # Query groups & model metadata
│           └── relationships.tmdl          # Star-schema relationships
├── scripts/                                # Automation & validation scripts
│   ├── fetch_forbes_images.py              # Forbes portrait URL harvester
│   ├── make_icons.py                       # Nav icon SVG generator (solid, no stroke)
│   └── validate_data.py                    # Cross-platform data & PBIP integrity suite
├── .gitattributes                          # Git LF normalization & TMDL rules
├── .gitignore                              # PBIP, Python, and OS ignore rules
├── CONTRIBUTING.md                         # Contribution guide & DAX standards
├── CODE_OF_CONDUCT.md                      # Community code of conduct
├── requirements-dev.txt                    # CI & Python test dependencies
├── README.md                               # Project homepage
└── SECURITY.md                             # Security & vulnerability reporting

---

## 🚀 Quickstart & Reproduction

### Prerequisites
- [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (PBIP Developer Mode enabled)
- [Git](https://git-scm.com/)
- [Python 3.10+](https://www.python.org/) (optional, for validation tests)

### 3-Step Setup

# 1. Clone the repository
git clone https://github.com/<your-username>/Global-Billionaire-Wealth-2026.git
cd Global-Billionaire-Wealth-2026

# 2. Run data integrity & semantic model validation
python scripts/validate_data.py

# 3. Launch Power BI Developer Project
# Open 'powerbi/Global_Billionaire_Wealth_2026.pbip' in Power BI Desktop

---

## 📖 Documentation Suite

Deep-dive documentation available in [docs/](docs/):

| Resource | Scope & Purpose |
| :--- | :--- |
| 📘 [Data Dictionary](docs/data_dictionary.md) | Full dimensional schema dictionary (DimCountry, DimIndustry, FactBillionaire, FactCountrySnapshot). |
| ❓ [Business Questions](docs/business_questions.md) | Detailed analysis of 11 core macroeconomic and demographic research questions with DAX formulations. |
| 🛡 [Data Quality Log](docs/data_quality_log.md) | Audit logs, Power Query QA queries, fallen billionaire handling, and outlier registry. |
| 🔬 [Methodology & Limitations](docs/methodology_and_limitations.md) | Economic stock vs. flow analysis, residency distortions, and valuation constraints. |
| 🔄 [ETL & Measures Changelog](docs/changelog_etl_and_measures.md) | Every ETL and measure change with reasons, verification results, and open decisions. |
| 🛠 [Dev Local Source Switch](docs/dev-local-source-switch.md) | Local CSV mode for a dev branch (placeholder paths; never merge into main). |

---

## 📜 Data Source & Attribution

- **Raw Data Source**: [Kaggle: Global Billionaire Wealth to GDP (2026)](https://www.kaggle.com/datasets/kanchana1990/global-billionaire-wealth-to-gdp-2026/data) curated by **kanchana1990**.
- **Wealth Disclosures**: Forbes Real-Time Billionaires Index (April 2026).
- **Macroeconomic Indicators**: The World Bank Group (World Development Indicators: Nominal GDP in USD & National Population).

> [!NOTE]
> **Macroeconomic Vintage & Reference Years**: Country-level GDP and population values use the most recent available source data incorporated into the April 10, 2026 analytical snapshot. GDP reference years vary by country. Liechtenstein has a 2022 GDP observation and is retained as a documented historical-vintage exception pending source-level verification. Original source values are preserved to maintain reproducibility.

---

<div align="center">

**Built with Power BI Developer Mode (PBIP) • Tabular Model Definition Language (TMDL)**

*Crafted for Data Analysts, BI Engineers, and Macroeconomists.*

</div>

