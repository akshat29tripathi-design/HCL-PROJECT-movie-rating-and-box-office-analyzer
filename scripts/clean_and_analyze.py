"""Clean sample data, derive metrics, export summary workbook and plots."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOCS = ROOT / "docs"


def main():
    raw = pd.read_csv(DATA / "raw_movies.csv")
    df = raw.copy()
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    numeric = ["production_budget_usd_m", "marketing_budget_usd_m", "domestic_gross_usd_m", "international_gross_usd_m", "worldwide_gross_usd_m", "audience_rating", "critic_rating", "vote_count", "runtime_minutes"]
    for col in numeric:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["genre"] = df["genre"].fillna("").astype(str).str.strip().replace("", "Unknown")
    df["marketing_budget_usd_m"] = df["marketing_budget_usd_m"].fillna(df["production_budget_usd_m"] * .25)
    df["runtime_minutes"] = df["runtime_minutes"].fillna(df["runtime_minutes"].median())
    # Recompute total from component grosses to preserve a transparent definition.
    df["worldwide_gross_usd_m"] = df[["domestic_gross_usd_m", "international_gross_usd_m"]].sum(axis=1, min_count=1).round(2)
    df["release_year"] = df["release_date"].dt.year.astype("Int64")
    df["release_month"] = df["release_date"].dt.month.astype("Int64")
    df["roi_multiple"] = ((df["worldwide_gross_usd_m"] - df["production_budget_usd_m"]) / df["production_budget_usd_m"]).round(3)
    df["budget_tier"] = pd.cut(df["production_budget_usd_m"], [-float("inf"), 20, 60, float("inf")], labels=["Low (<$20m)", "Mid ($20m-$60m)", "High (>$60m)"])
    df = df.dropna(subset=["movie_id", "release_date", "production_budget_usd_m", "worldwide_gross_usd_m"])
    df.to_csv(DATA / "cleaned_movies.csv", index=False)

    by_genre = df.groupby("genre", observed=True).agg(movie_count=("movie_id", "count"), avg_worldwide_gross_usd_m=("worldwide_gross_usd_m", "mean"), median_worldwide_gross_usd_m=("worldwide_gross_usd_m", "median"), avg_audience_rating=("audience_rating", "mean"), avg_roi_multiple=("roi_multiple", "mean")).reset_index().round(2)
    by_year = df.groupby("release_year", observed=True).agg(movie_count=("movie_id", "count"), worldwide_gross_usd_m=("worldwide_gross_usd_m", "sum"), avg_audience_rating=("audience_rating", "mean")).reset_index().round(2)
    by_month = df.groupby("release_month", observed=True).agg(movie_count=("movie_id", "count"), avg_worldwide_gross_usd_m=("worldwide_gross_usd_m", "mean")).reset_index().round(2)
    correlation = df[["audience_rating", "critic_rating", "production_budget_usd_m", "worldwide_gross_usd_m", "roi_multiple"]].corr(numeric_only=True).round(3)
    quality = pd.DataFrame({"metric": ["raw rows", "clean rows", "missing audience ratings", "missing critic ratings", "duplicate movie IDs", "synthetic dataset"], "value": [len(raw), len(df), int(df.audience_rating.isna().sum()), int(df.critic_rating.isna().sum()), int(df.movie_id.duplicated().sum()), "Yes"]})
    by_genre.to_csv(DATA / "genre_summary.csv", index=False)
    by_year.to_csv(DATA / "year_summary.csv", index=False)
    by_month.to_csv(DATA / "month_summary.csv", index=False)
    correlation.to_csv(DATA / "correlations.csv")
    quality.to_csv(DATA / "data_quality.csv", index=False)
    try:
        with pd.ExcelWriter(DATA / "analysis_summary.xlsx", engine="openpyxl") as writer:
            by_genre.to_excel(writer, sheet_name="Genre_Summary", index=False)
            by_year.to_excel(writer, sheet_name="Year_Summary", index=False)
            by_month.to_excel(writer, sheet_name="Month_Summary", index=False)
            correlation.to_excel(writer, sheet_name="Correlations")
            quality.to_excel(writer, sheet_name="Data_Quality", index=False)
    except ImportError:
        print("openpyxl unavailable; CSV summaries were saved instead of the Excel workbook.")
    DOCS.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid", palette="muted")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=df, x="audience_rating", y="worldwide_gross_usd_m", hue="genre", alpha=.7, ax=ax)
    ax.set(title="Audience rating vs worldwide gross (synthetic sample)", xlabel="Audience rating (0–10)", ylabel="Worldwide gross (USD millions)")
    fig.tight_layout(); fig.savefig(DOCS / "rating_vs_box_office.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(10, 6))
    order = by_genre.sort_values("avg_worldwide_gross_usd_m", ascending=False).genre
    sns.barplot(data=by_genre, x="genre", y="avg_worldwide_gross_usd_m", order=order, ax=ax)
    ax.tick_params(axis="x", rotation=35)
    ax.set(title="Average worldwide gross by genre (synthetic sample)", xlabel="Genre", ylabel="Average gross (USD millions)")
    fig.tight_layout(); fig.savefig(DOCS / "gross_by_genre.png", dpi=160); plt.close(fig)
    print(f"Cleaned {len(df)} rows; outputs saved under data/ and docs/.")

if __name__ == "__main__":
    main()




