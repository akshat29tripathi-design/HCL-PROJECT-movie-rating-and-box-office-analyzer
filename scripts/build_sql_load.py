"""Build Oracle INSERT statements from cleaned_movies.csv."""
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]

def q(v):
    if pd.isna(v): return "NULL"
    return "'"+str(v).replace("'","''")+"'"
def num(v): return "NULL" if pd.isna(v) else str(float(v))
def main():
    df=pd.read_csv(ROOT/"data"/"cleaned_movies.csv")
    genres=sorted(df.genre.dropna().unique())
    lines=["-- Generated from cleaned_movies.csv. Run 01_ddl.sql first.","SET DEFINE OFF;", ""]
    for i,g in enumerate(genres,1):
        lines.append(f"INSERT INTO DIM_GENRE (GENRE_KEY, GENRE_NAME) VALUES ({i}, {q(g)});")
    lines.append("")
    dates=sorted(df.release_date.dropna().unique())
    for i,d in enumerate(dates,1):
        dt=pd.Timestamp(d)
        lines.append(f"INSERT INTO DIM_DATE (DATE_KEY, RELEASE_DATE, RELEASE_YEAR, RELEASE_MONTH, RELEASE_QUARTER) VALUES ({i}, DATE '{dt:%Y-%m-%d}', {dt.year}, {dt.month}, {((dt.month-1)//3)+1});")
    genre_ids={g:i for i,g in enumerate(genres,1)}
    date_ids={d:i for i,d in enumerate(dates,1)}
    lines.append("")
    cols="MOVIE_ID, TITLE, DATE_KEY, GENRE_KEY, PRODUCTION_BUDGET_USD_M, MARKETING_BUDGET_USD_M, DOMESTIC_GROSS_USD_M, INTERNATIONAL_GROSS_USD_M, WORLDWIDE_GROSS_USD_M, AUDIENCE_RATING, CRITIC_RATING, VOTE_COUNT, RUNTIME_MINUTES"
    for _,r in df.iterrows():
        vals=[q(r.movie_id),q(r.title),str(date_ids[r.release_date]),str(genre_ids[r.genre]),num(r.production_budget_usd_m),num(r.marketing_budget_usd_m),num(r.domestic_gross_usd_m),num(r.international_gross_usd_m),num(r.worldwide_gross_usd_m),num(r.audience_rating),num(r.critic_rating),str(int(r.vote_count)),str(int(r.runtime_minutes))]
        lines.append(f"INSERT INTO FACT_MOVIE ({cols}) VALUES ({', '.join(vals)});")
    lines.extend(["", "COMMIT;", ""])
    out=ROOT/"sql"/"02_load.sql"; out.write_text("\n".join(lines),encoding="utf-8"); print(f"Wrote {len(df)} movie rows to {out}")
if __name__=="__main__": main()
