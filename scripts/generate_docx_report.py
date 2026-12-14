"""Create a concise Word project report, with a Markdown fallback."""
from pathlib import Path
import pandas as pd
try:
    from docx import Document
    from docx.shared import Inches
except ImportError:
    Document = None
ROOT=Path(__file__).resolve().parents[1]

def main():
    df=pd.read_csv(ROOT/"data"/"cleaned_movies.csv")
    if Document is None:
        report=ROOT/"docs"/"Movie_Analysis_Project_Report.md"
        report.write_text("""# Movie Ratings and Box Office Analysis Project Report

**Dataset notice:** This is a synthetic demonstration dataset. Do not present its values as real market results.

## Objective
Explore relationships between audience and critic ratings, genre, release timing, budget, and worldwide box office gross.

## Data and methods
The reproducible generator creates 240 fictional records. Cleaning standardizes dates and numeric fields, fills selected descriptive gaps, recomputes worldwide gross as domestic plus international gross, and derives release year/month, budget tier, and ROI multiple.

ROI multiple = (worldwide gross − production budget) / production budget. It excludes marketing and other costs and is not profit.

## Limitations
Correlation is descriptive, not causal. The sample omits inflation, streaming revenue, release windows, market differences, and many commercial factors. Replace it with properly sourced and licensed data before making factual claims.
""", encoding="utf-8")
        print(f"Created {report}")
        return
    doc=Document(); doc.add_heading("Movie Ratings and Box Office Analysis",0)
    doc.add_paragraph("Project report | Demonstration dataset is synthetic and should not be cited as real market data.")
    doc.add_heading("Objective",level=1)
    doc.add_paragraph("Explore how audience and critic ratings, genre, release timing, and production budget relate to domestic and international box office gross.")
    doc.add_heading("Data and methods",level=1)
    doc.add_paragraph(f"The cleaned sample contains {len(df)} fictional movie records. Python standardizes dates and numeric fields, fills selected missing descriptive values, recomputes worldwide gross from domestic plus international gross, and derives release year/month, budget tier, and ROI multiple.")
    doc.add_paragraph("ROI multiple is defined as (worldwide gross − production budget) / production budget. It excludes marketing, distribution, talent participation, taxes, and other costs; it is not profit.")
    doc.add_heading("Exploratory visuals",level=1)
    for image in [ROOT/"docs"/"gross_by_genre.png", ROOT/"docs"/"rating_vs_box_office.png"]:
        if image.exists(): doc.add_picture(str(image),width=Inches(6.1))
    doc.add_heading("Interpretation guide",level=1)
    doc.add_paragraph("Use the charts as a workflow demonstration only. Check group sizes, outliers, and rating vote counts. Correlation does not show that a higher rating causes higher gross.")
    doc.add_heading("Limitations and next steps",level=1)
    doc.add_paragraph("Replace synthetic records with properly licensed, sourced data. Record source and collection date, adjust revenue for inflation, and account for release window and market differences before drawing substantive conclusions.")
    out=ROOT/"docs"/"Movie_Analysis_Project_Report.docx"; doc.save(out); print(f"Created {out}")
if __name__=="__main__": main()
