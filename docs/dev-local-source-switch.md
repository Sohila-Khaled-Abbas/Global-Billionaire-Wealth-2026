# Dev branch only: Web/Local source switch

`main` is Web-only (no `File.Contents` anywhere) so scheduled refresh works in the
Power BI Service without a gateway. For local development, create a branch such as
`dev/local-source-switch` from `main` and apply the objects below in
`definition/expressions.tmdl`. **Never merge this into `main`.**

Paths below are placeholders. Replace them with your own clone location locally and
do not commit personal machine paths.

## Parameters (group `00_Parameters & Functions`)

```m
// p_SourceMode
"Web" meta [IsParameterQuery = true, IsParameterQueryRequired = true, Type = "Text", List = {"Web", "Local"}, DefaultValue = "Web"]

// p_DataFolderPath  (Local mode: the repo's data\raw folder)
"C:\path\to\Global-Billionaire-Wealth-2026\data\raw" meta [IsParameterQuery = true, IsParameterQueryRequired = false, Type = type text]

// p_EnrichedFolderPath  (Local mode: the repo's data\enriched folder)
"C:\path\to\Global-Billionaire-Wealth-2026\data\enriched" meta [IsParameterQuery = true, IsParameterQueryRequired = false, Type = type text]
```

`p_GitHubRef` already exists on `main` (Web mode ref, default `main`).

## src_BillionaireIndividual (group `01_Source`)

```m
let
    FileName = "billionaire_individual_2026.csv",

    SourceBinary =
        if p_SourceMode = "Local" then
            File.Contents(p_DataFolderPath & "\" & FileName)
        else if p_SourceMode = "Web" then
            Web.Contents(
                "https://raw.githubusercontent.com",
                [RelativePath = "Sohila-Khaled-Abbas/Global-Billionaire-Wealth-2026/" & p_GitHubRef & "/data/raw/" & FileName]
            )
        else
            error Error.Record("Invalid parameter", "p_SourceMode must be 'Web' or 'Local'", p_SourceMode),

    CsvData = Csv.Document(SourceBinary, [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(CsvData, [PromoteAllScalars = true])
in
    PromotedHeaders
```

## src_BillionaireCountry (group `01_Source`)

Same as above with `FileName = "billionaire_country_aggregate_2026.csv"`.

## src_ForbesImages (group `01_Source`)

```m
let
    FileName = "forbes_images.csv",

    SourceBinary =
        if p_SourceMode = "Local" then
            File.Contents(p_EnrichedFolderPath & "\" & FileName)
        else if p_SourceMode = "Web" then
            Web.Contents(
                "https://raw.githubusercontent.com",
                [RelativePath = "Sohila-Khaled-Abbas/Global-Billionaire-Wealth-2026/" & p_GitHubRef & "/data/enriched/" & FileName]
            )
        else
            error Error.Record("Invalid parameter", "p_SourceMode must be 'Web' or 'Local'", p_SourceMode),

    Source = Csv.Document(SourceBinary, [Delimiter = ",", Columns = 2, Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    ChangedTypes = Table.TransformColumnTypes(Source, {{"Column1", type text}, {"Column2", type text}})
in
    ChangedTypes
```

## Notes

- Verified on the combined model: Local and Web modes both reproduce 3,384 fortunes,
  80 countries, USD 19.6395T, 66.6371% self-made, USA 42.4799% of global wealth,
  reconciliation delta 0, and 453 image URLs.
- Web mode with `p_GitHubRef = main` fails loudly (HTTP 404) until
  `data/enriched/forbes_images.csv` is merged into `main`.
- Privacy levels (Desktop: File > Options and settings > Data source settings):
  `https://raw.githubusercontent.com` = Anonymous + Public; local CSV paths = Organizational.
- Whether the Service demands a gateway when `File.Contents` sits in an unused branch was
  not tested. That uncertainty is why `main` carries the Web-only version.
