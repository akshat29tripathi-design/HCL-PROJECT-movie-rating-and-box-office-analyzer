# Movie Ratings and Box Office Analysis

A portfolio style data analytics project examining how audience ratings, genre, release timing, budget, and marketing relate to box office performance. It follows the supplied example repository's structure: `data/`, `scripts/`, `sql/`, `docs/`, and `dashboard/`.

> **Dataset note:** The included records are synthetic sample data for demonstrating the workflow. They are not verified real world movie grosses or ratings. Replace them with a licensed dataset before making factual claims.

## Problem statement

Studios, distributors, and audiences see many films each year, but it is not obvious how ratings relate to commercial performance. This project prepares a reproducible analysis to answer:

- Which genres and release months have the highest average worldwide gross?
- Do audience ratings move with box office revenue, and does the pattern change by genre or budget tier?
- Which films have strong return on production budget, and which earned high ratings despite modest revenue?
- How have annual revenue, ratings, and release volume changed over time?

Correlation is descriptive and does not establish that ratings cause revenue. Revenue, budget and marketing fields use USD millions in this sample.

## Tools

- Python 3.10+ with pandas, numpy, matplotlib, seaborn, openpyxl
- Oracle SQL / PL/SQL compatible schema and analysis queries
- Power BI Desktop for an interactive dashboard

## Folder structure

```text
movie-ratings-box-office-analysis/
├── data/
│   ├── raw_movies.csv
│   ├── cleaned_movies.csv
│   ├── analysis_summary.xlsx           # Optional; produced when openpyxl is installed
│   └── genre/year/month/correlation/data quality CSV summaries
├── scripts/
│   ├── generate_data.py
│   ├── clean_and_analyze.py
│   ├── generate_schema_diagram.py
│   ├── build_sql_load.py
│   └── generate_docx_report.py
├── sql/
│   ├── 01_ddl.sql
│   ├── 02_load.sql
│   └── 03_analysis_queries.sql
├── docs/
│   ├── star_schema.png
│   └── Movie_Analysis_Project_Report.md  # Word generator can produce .docx
├── dashboard/
│   ├── power_bi_template_guide.md
│   └── theme.json
└── README.md
```

## Run the Python workflow

From this folder:

```bash
python -m pip install -r requirements.txt
python scripts/generate_data.py
python scripts/clean_and_analyze.py
python scripts/generate_schema_diagram.py
python scripts/generate_docx_report.py
```

The cleaning script reads `data/raw_movies.csv`, standardizes fields, handles missing values, derives ROI and budget tiers, writes `data/cleaned_movies.csv`, CSV summaries, and charts to `docs/`. When `openpyxl` is installed it also writes an Excel workbook. The report script creates a Word report when `python-docx` is installed and otherwise writes a Markdown report. The generator uses a fixed random seed so the sample is reproducible.

## Data dictionary

| Field | Meaning |
|---|---|
| movie_id | Stable sample record key |
| title | Film title (sample titles are fictional) |
| release_date | Release date |
| genre | Primary genre |
| production_budget_usd_m | Production budget, USD millions |
| marketing_budget_usd_m | Marketing estimate, USD millions |
| domestic_gross_usd_m | Domestic box office, USD millions |
| international_gross_usd_m | International box office, USD millions |
| worldwide_gross_usd_m | Domestic + international gross, USD millions |
| audience_rating | Audience rating from 0 to 10 |
| critic_rating | Critic rating from 0 to 100 |
| vote_count | Number of audience votes in the sample |
| runtime_minutes | Runtime in minutes |
| release_month / release_year | Derived calendar fields |
| roi_multiple | (worldwide gross - production budget) / production budget; excludes marketing and other costs, so it is not studio profit |

## Oracle workflow

Run `sql/01_ddl.sql`, then run `python scripts/build_sql_load.py` to generate the complete `sql/02_load.sql` from the cleaned CSV. Execute it in SQL Developer / Oracle Live SQL, followed by `03_analysis_queries.sql`.

## Power BI dashboard guide

Follow `dashboard/power_bi_template_guide.md` to import the cleaned CSV, create measures, and build the report. Suggested pages: Overview, Genre & Seasonality, Ratings vs Revenue, and Film Detail. Use USD millions on axes, show the synthetic-data notice, and do not label ROI as profit.

## Limitations and next steps

The generated dataset is synthetic, small, and designed to exercise analysis steps. It contains no inflation adjustment, streaming revenue, theatrical release window, ticket price, franchise status, or comparable market-level controls. A real study should document the source, licensing, collection date, currency, definitions, and missingness; inflation-adjust gross by release year; and compare like-for-like markets and release windows.


