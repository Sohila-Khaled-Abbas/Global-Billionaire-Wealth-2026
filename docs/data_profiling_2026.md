# Data Profiling — 2026 Baseline and Model Changes

The baseline column profile was captured from the open PBIP semantic model with `INFO.VIEW.COLUMNS()`, `COUNTROWS`, distinct-value counts, blank counts, and column min/max DAX queries. CSV checks were independently calculated from both immutable raw files. Distinct counts exclude blanks; blank results from `COUNTROWS` are reported as zero. The two added `FactBillionaire` columns below are derived/display fields; their counts were verified against the source files and model definitions.

The model has 5 tables, 84 named Power Query expressions, and 55 TMDL-defined data columns after adding the hidden country display copy and age-band sort key. `INFO.VIEW.COLUMNS()` also returns 5 hidden engine-generated `RowNumber-*` columns; these are not authored model fields and are excluded below. `_Measures` has no authored data columns and contains 62 measures. The four dimensional/fact tables are the only partitioned, loaded tables.

## Column profile

`Rows / distinct / nulls (%) / min–max / type / summarizeBy / hidden`

### DimCountry (80 rows)

| Column | Rows / distinct / nulls | Min–max | Type | SummarizeBy | Hidden |
|---|---:|---|---|---|---|
| `iso3` | 80 / 80 / 0 (0%) | AFG–ZWE | Text | None | No |
| `country` | 80 / 80 / 0 (0%) | Afghanistan–Zimbabwe | Text | None | No |
| `wb_country_name` | 80 / 80 / 0 (0%) | Afghanistan–Zimbabwe | Text | None | No |
| `country_display_label` | 80 / 80 / 0 (0%) | Afghanistan (AFG)–Zimbabwe (ZWE) | Text | None | No |
| `country_name_alignment` | 80 / 2 / 0 (0%) | Different source label–Same label | Text | None | No |

### DimIndustry (18 rows)

| Column | Rows / distinct / nulls | Min–max | Type | SummarizeBy | Hidden |
|---|---:|---|---|---|---|
| `industry` | 18 / 18 / 0 (0%) | Automotive–Telecom | Text | None | No |

### FactBillionaire (3,384 rows)

| Column | Rows / distinct / nulls | Min–max | Type | SummarizeBy | Hidden |
|---|---:|---|---|---|---|
| `rank` | 3,384 / 3,083 / 0 (0%) | 1–3,381 | Integer | None | No |
| `gender` | 3,384 / 2 / 0 (0%) | F–M | Text | None | No |
| `age` | 3,384 / 82 / 48 (1.42%) | 20–104 | Integer | None | No |
| `iso3` | 3,384 / 80 / 0 (0%) | AFG–ZWE | Text | None | Yes |
| `net_worth_usd` | 3,384 / 3,083 / 0 (0%) | 0–800,629,059,000 | Currency | Sum | No |
| `self_made` | 3,384 / 2 / 0 (0%) | FALSE–TRUE | True/False | None | No |
| `forbes_uri` | 3,384 / 3,384 / 0 (0%) | abbas-sajwani–zygmunt-solorz | Text | None | Yes |
| `scrape_timestamp` | 3,384 / 1 / 0 (0%) | 2026-04-10 21:32:00–2026-04-10 21:32:00 | Date | None | Yes |
| `birth_year` | 3,384 / 84 / 48 (1.42%) | 1921–2005 | Integer | None | No |
| `snapshot_date` | 3,384 / 1 / 0 (0%) | 2026-04-10–2026-04-10 | Date | None | No |
| `wealth_gdp_ratio_pct` | 3,384 / 3,043 / 4 (0.12%) | 0.001391–757.31327 | Number | None | No |
| `wealth_per_citizen_usd` | 3,384 / 3,095 / 4 (0.12%) | 0.6919–181,457.2081 | Currency | None | No |
| `wealth_country_share_pct` | 3,384 / 2,529 / 0 (0%) | 0–100 | Number | None | No |
| `age_band` | 3,384 / 8 / 0 (0%) | 30–39–Under 30* | Text | None | No |
| `self_made_label` | 3,384 / 2 / 0 (0%) | Inherited / family wealth–Self-made | Text | None | No |
| `wealth_tier` | 3,384 / 6 / 0 (0%) | $100B+–Below $1B* | Text | None | No |
| `wealth_tier_sort` | 3,384 / 6 / 0 (0%) | 1–6 | Integer | None | No |
| `age_band_sort` | 3,384 / 8 / 0 (0%) | 1–8 | Integer | None | Yes |
| `country` | 3,384 / 80 / 0 (0%) | Afghanistan–Zimbabwe | Text | None | Yes |
| `person_name` | 3,384 / 3,383 / 0 (0%) | A. Jayson Adair–Zygmunt Solorz & family | Text | None | No |
| `source_of_wealth` | 3,384 / 1,088 / 0 (0%) | 3D printing–Zoom Video Communications* | Text | None | No |
| `industry` | 3,384 / 18 / 0 (0%) | Automotive–Telecom | Text | None | No |
| `state` | 3,384 / 82 / 1,842 (54.43%) | Alabama–Zhejiang | Text | None | No |
| `city` | 3,384 / 892 / 49 (1.45%) | A Coruña–Zurich | Text | None | No |

### FactCountrySnapshot (80 rows)

| Column | Rows / distinct / nulls | Min–max | Type | SummarizeBy | Hidden |
|---|---:|---|---|---|---|
| `iso3` | 80 / 80 / 0 (0%) | AFG–ZWE | Text | None | No |
| `country_wealth_rank` | 80 / 80 / 0 (0%) | 1–80 | Integer | None | No |
| `billionaire_count` | 80 / 36 / 0 (0%) | 1–978 | Integer | Sum | No |
| `total_wealth_usd_m` | 80 / 80 / 0 (0%) | 1,000–8,342,857.33 | Currency | Sum | No |
| `total_wealth_usd` | 80 / 80 / 0 (0%) | 1,000,000,000–8,342,857,350,000 | Currency | Sum | No |
| `mean_wealth_usd_m` | 80 / 80 / 0 (0%) | 1,000–17,618.62 | Number | None | No |
| `median_wealth_usd_m` | 80 / 80 / 0 (0%) | 1,000–17,618.62 | Number | None | No |
| `max_wealth_usd_m` | 80 / 80 / 0 (0%) | 1,000–800,629.06 | Number | None | No |
| `self_made_count` | 80 / 32 / 0 (0%) | 0–706 | Integer | Sum | No |
| `self_made_ratio_pct` | 80 / 42 / 0 (0%) | 0–100 | Number | None | No |
| `mean_age` | 80 / 70 / 0 (0%) | 26–94 | Number | None | No |
| `country_wealth_gdp_pct` | 80 / 80 / 0 (0%) | 0.3499–860.6817 | Number | None | No |
| `billionaires_per_million_pop` | 80 / 80 / 0 (0%) | 0.004–51.7719 | Number | None | No |
| `wealth_concentration_tier` | 80 / 5 / 0 (0%) | Extreme (≥40% of GDP)–Very High (20–40%)* | Text | None | No |
| `gdp_per_billionaire_bn` | 80 / 78 / 0 (0%) | 0.56–371.57 | Number | None | No |
| `sector_dominance_score` | 80 / 58 / 0 (0%) | 12.2–100 | Number | None | No |
| `gdp_usd` | 80 / 80 / 0 (0%) | 1,122,388,888.8889–28,750,956,130,731.2 | Currency | Sum | No |
| `population` | 80 / 80 / 0 (0%) | 38,631–1,450,935,791 | Integer | Sum | No |
| `gdp_year` | 80 / 3 / 0 (0%) | 2022–2024 | Integer | None | No |
| `snapshot_date` | 80 / 1 / 0 (0%) | 2026-04-10–2026-04-10 | Date | None | No |
| `wealth_concentration_sort` | 80 / 5 / 0 (0%) | 1–5 | Integer | None | No |
| `gdp_vintage_status` | 80 / 3 / 0 (0%) | 2023 reference–Earlier vintage – review | Text | None | No |
| `wealth_gdp_comparison` | 80 / 2 / 0 (0%) | 100% or above–Below 100% | Text | None | No |
| `top_billionaire` | 80 / 80 / 0 (0%) | Alexey Mordashov & family–Zhang Yiming | Text | None | No |
| `dominant_industry_by_wealth` | 80 / 13 / 0 (0%) | Construction & Engineering–Telecom | Text | None | No |

\* Min/max for text columns are model-collation lexical bounds, not business ordering.

## Baseline checks and findings

| Check | Result |
|---|---|
| Row counts and cardinalities | 3,384 individuals, 80 countries, 18 industries. |
| Global wealth reconciliation | Both USD fact columns sum to **$19,639,549,736,000**; delta **$0**. The requested reference $19,639,549,700,000 is $36,000 lower. The million-dollar source columns sum to $19,639,549.70M (rounding at source precision explains the small difference). |
| Expected nulls | State 1,842; city 49; age and birth year 48 each; individual wealth/GDP ratio and wealth per citizen 4 each. All match. |
| Rank ties / zero-wealth records | Four records share rank 3,381 and have $0 net worth: Elizabeth Holmes, Gary Wang, Rene Benko, Sam Bankman-Fried. |
| Duplicate names | One duplicate name, `Zhou Jian`: two distinct records (ranks 2,383 and 2,444; China; Energy and Technology). Do not use name as a key. |
| Wealth precision | Individual `net_worth_usd` vs `net_worth_usd_m × 1,000,000` differs by at most $5,000 per row; the model's total USD facts still reconcile exactly. |
| Age and birth year | All nonblank pairs sum to 2025 or 2026 (1,934 and 1,402 records respectively); none fall outside that one-year assessment window. |
| Country wealth shares | Maximum deviation from 100% per country is 0.002 percentage points; none exceed 0.01 percentage points. |
| GDP years | 2024: 74 countries; 2023: 5; 2022: 1 (Liechtenstein, as documented). |
| Industry / country keys | All 18 individual industries match `DimIndustry`; all 80 country keys match `DimCountry`; no orphan fact keys. Raw `industries` equals `primary_industry` for all 3,384 rows and has no delimiters. |
| Top 10 fortunes | Elon Musk ($800.63B), Larry Page ($260.90B), Jeff Bezos ($248.78B), Sergey Brin ($240.74B), Mark Zuckerberg ($216.09B), Larry Ellison ($179.06B), Jensen Huang ($163.29B), Michael Dell ($158.99B), Bernard Arnault & family ($151.35B), Rob Walton & family ($144.97B). |
| Wealth/GDP above 100% | St. Kitts and Nevis 860.6817%; Eswatini 362.6063%; Cyprus 148.68%; Belize 114.7716%; Hong Kong 103.8646%. Flagged, not removed. |

## Specification alignment and model changes

- `gdp_vintage_status` now classifies 74 countries as `2024 reference`, 5 as `2023 reference`, and Liechtenstein as `Earlier vintage – review` for its documented 2022 exception. Source GDP values are unchanged.
- `FactCountrySnapshot.iso3` is many-to-one with single-direction filtering to `DimCountry`; the 80 current snapshot keys are unique. `DimIndustry[industry]` has a direct 1:* relationship to `FactBillionaire[industry]`. The README and data dictionary now match these relationships.
- USD fields and model query culture now use `en-US`; the prior `en-AE` hints were inconsistent with USD formats and caused Power BI refresh/calculation errors on the active model.
- A hidden `FactBillionaire[country]` display copy supports the approved Country > State > City hierarchy; source label comparison across the individual and aggregate CSVs found no country/ISO3 mismatches. `iso3` remains the relationship key.
- Age band, wealth tier, and wealth concentration labels now use explicit numeric sort columns.
- `_Measures` is measure-only in TMDL; its dummy M partition was removed.
- `_Measures` contains 62 measures grouped into Core, Concentration, Demographics, Industry, and Data Quality folders, with target/variance/status measures for the agreed headline KPIs.
- DAX validation against the open model returned 3,384 billionaires, 80 countries, 18 industries, $19,639,549,736,000 wealth, 66.6371% self-made, USA wealth/GDP of 29.0177%, a zero reconciliation delta, and five countries above 100% wealth/GDP. The corrected Top Country Share KPI is the USA's share of global wealth (42.4799%, displayed as 42.5%), not its 29.0% wealth/GDP ratio. Country-, industry-, and tier-grain queries returned expected totals. The Top 10 Share measure was corrected to respect the current cohort filters; its tier-level results are now bounded by each tier's wealth.
- The user brief refers to `rank` as a key, but the four source rank ties mean it is not unique. The model's grain audit instead checks `forbes_uri` + `snapshot_date`; no report-facing field was renamed.
- The KPI correction sets `Top Country Share %` to a 42.5% snapshot benchmark for the top country's share of selected global billionaire wealth, with lower concentration favorable. The 10% `Wealth to GDP %` benchmark is the Moderate/High tier boundary, not a goal; lower concentration remains the favorable direction. Average-age status is descriptive only and does not imply a favorable direction.
- Power Query exposes 84 named expressions across 9 groups, but only the four dimensions/facts have partitions. The remote Forbes/index/ISO expressions are QA-only and are not dependencies of loaded tables. They can still fail when manually refreshed offline; no empty-data fallback was added because that could make QA appear successful without source data.
- The individual source's `scrape_timestamp` is parsed as UTC `datetimezone` in staging, but the imported model column is `Date`/DateTime metadata; Power BI's tabular column does not retain a timezone type.
- The docs describe a multi-industry bridge, but the baseline CSV contains one primary industry per person and no delimiter-separated values. A production bridge is not required for this snapshot and would need allocation rules to avoid duplicating wealth.
- `FactCountrySnapshot` has one snapshot date only; a `DimDate` is not justified for the current model.
- `p_DataFolderPath` is a user-configurable parameter and currently contains this workstation's absolute `data\raw` path. When moving the repository, change this parameter once in Power Query; both CSV connectors reference it. It is not a relative path, so a move still requires that parameter update.
