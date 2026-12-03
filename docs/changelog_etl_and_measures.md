# Changelog: Web-only ETL, source freshness, reconciliation gate, measure guards

Scope: Power BI semantic model `Global_Billionaire_Wealth_2026` (PBIP/TMDL). Made through the Power BI
Modeling MCP against the open model, then verified by DAX after a full Web refresh.

## Changes

### Measures
| Change | Reason |
|---|---|
| `Wealth to GDP %` returns BLANK whenever any `FactBillionaire` filter other than `country`/`iso3` is active (industry, wealth tier, age band, gender, self-made, state, city, person). Description states it is only meaningful at global and country grain. | A slice of wealth divided by whole-country GDP is not a valid ratio. Previously only industry was guarded; tier, age band, gender and self-made produced misleading values. |
| `Wealth to GDP % Status` is BLANK wherever the ratio is BLANK. | Without the guard, BLANK = 0 would read as "at target". |
| `Rank by Industry` wrapped in `HASONEVALUE(DimIndustry[industry])`; total row is BLANK. | The total row ranked 1, which is meaningless. (`HASONE` is not a DAX function.) |
| Descriptions updated for `Wealth to GDP %`, its Status, and `Rank by Industry`. | Document the guard behavior. |

Already present on the branch, verified and not re-applied: `"USD "` format strings on all 15 USD measures (quoted literals for B and T), rounded Variance measures for Top 10 Share %, Female Share %, Avg Age and Avg Net Worth (all statuses read 0 at the snapshot), and notes on `Sector Dominance %`, `Top Country Share %` and `Top Country Share % Status`.

### ETL
| Change | Reason |
|---|---|
| `src_BillionaireIndividual`, `src_BillionaireCountry`, `src_ForbesImages` rewritten as Web-only: `Web.Contents("https://raw.githubusercontent.com", [RelativePath = ... & p_GitHubRef & ...])`. No `File.Contents`, no local path anywhere in the model. | Scheduled refresh in the Service without a gateway; no personal machine paths in a public repo. |
| Parameter `p_GitHubRef` added (default `main`). `p_DataFolderPath` removed (only the source queries referenced it). `p_SourceMode` and `p_EnrichedFolderPath` were not present. | Single, static, refresh-safe source definition. |
| `src_SourceFreshness` added (01_Source, load disabled): row count, latest scrape timestamp, git ref, UTC load time per source. | Make source freshness inspectable. |
| `qa_ReconciliationGate` added (05_QA & Reconciliation, load disabled). Compares staged sources to the baseline (3,384 fortunes; 80 countries; USD 19,639,549,736,000). `ETL ERROR` if the individual and country sources disagree with each other; `DATA CHANGE: old -> new` if they agree but differ from baseline; else `OK`. | Existing checks are hardcoded inside `tmp_` queries that never run during a refresh. This one separates a data change from an ETL fault and shows old vs new. |
| `src_ForbesLiveRoot` now reads `src_ForbesApiUpdated` instead of fetching `api/updated` a second time. Same date logic. | No query should read the same source twice. |
| `stg_ForbesImages` sets the two Forbes placeholder image URLs to null (11 people, listed below). Join key stays `person_name`. | The same URL was shared by unrelated people, so photos would be wrong. Images: 453 -> 442. |
| Query-group assignments verified (88 expressions, none unassigned). | Layout integrity. |

People whose image is now null: Dieter Schwarz, Karl Albrecht Jr. & family, Theo Albrecht Jr & family, R. Budi Hartono, Chen Jianhua, Lu Xiangyang, Wang Laisheng, Zhang Xuexin & family (one shared URL); Fernando Roberto Moreira Salles, Li Shuirong & family, Pang Kang (the other).

### Not changed, by decision
- Silent D-1 fallback (`try ... otherwise`) in `src_ForbesLiveRoot` kept as is (QA-only; not upstream of loaded tables).
- The 5 `Table.Buffer` calls kept (`int_ForbesIndustryMap`, `int_ForbesIndustryBridge`, `qa_ForbesLiveOnly`, `qa_BaselineNotInNovember`, `int_ForbesLiveBaselineReconciliation`). All buffer small tables and none is upstream of a loaded table.
- `wealth_gdp_ratio_pct`, `wealth_per_citizen_usd`, `wealth_country_share_pct` kept in `FactBillionaire`. They are per-person values, not country-level repeats.

## Verification (full Web refresh, `p_GitHubRef = main`)

| Check | Baseline | Result |
|---|---|---|
| Fortunes | 3,384 | 3,384 |
| Countries | 80 | 80 |
| Total wealth | USD 19.6395T | USD 19,639,549,736,000 (19.6395T) |
| Self-made ratio | 66.6371% | 66.6371% |
| USA share of global wealth | 42.4799% | 42.4799% |
| USA wealth / GDP | 29.0177% | 29.0177% |
| Global wealth / GDP | 18.633% | 18.633% |
| Reconciliation delta | 0 | 0 |
| Countries above 100% wealth/GDP | 5 | 5 |
| Images | 453 less 11 placeholders = 442 | 442 (the 11 named people blank, no shared URLs left) |
| DimCountry / DimIndustry / FactCountrySnapshot rows | 80 / 18 / 80 | 80 / 18 / 80 |
| `Wealth to GDP %` at industry, tier, gender, self-made, state grain | BLANK | BLANK |
| `Rank by Industry` total row / Technology | BLANK / 1 | BLANK / 1 |

Not measured: refresh time, loaded query count and model size cannot be read through the MCP.
`src_SourceFreshness` and `qa_ReconciliationGate` are load-disabled and could not be evaluated through DAX;
inspect both in the Power Query editor.

## Known limitations and notes
- Top Country Share % Status compares values rounded to 0.1 percentage point, so 42.48% vs a 42.5% target reads 0.
- `Countries Above 100% Wealth/GDP` is not additive across wealth tiers (a country can appear in several).
- Measure count is 69: 62 documented measures plus 7 report-shell measures (`Home_Landing_HTML`, `Home_Top5_HTML`, `App_Shell_CSS`, `Shell_ExecOverview_HTML`, `Sidebar_HTML`, `Header_ExecOverview_HTML`, `Forbes_Logo_URI`). `Home_Landing_HTML`, `Shell_ExecOverview_HTML` and `Header_ExecOverview_HTML` use `[Wealth to GDP %]`, so in industry- or tier-filtered contexts that KPI renders as BLANK. They evaluate without error; check the visuals.
- `stg_BillionaireIndividual` also standardizes country labels (more than type, trim, prune and rename). Behavior-preserving; left in place.
- Scheduled refresh in the Service was not tested from here. The model now has no `File.Contents` calls, but credentials and privacy levels (Anonymous, Public for `raw.githubusercontent.com`) must be set on the semantic model in the Service.

## Left for your decision
- Remove or keep the silent D-1 fallback in `src_ForbesLiveRoot`.
- Remove the 5 `Table.Buffer` calls once refresh time can be measured.
- Whether to enforce `qa_ReconciliationGate` as a hard stop (it currently reports; it does not fail the refresh).
- Treat the Local-switch variant as dev-branch only (`docs/dev-local-source-switch.md`).
