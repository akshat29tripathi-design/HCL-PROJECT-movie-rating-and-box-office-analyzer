"""Generate a reproducible synthetic movie dataset for project demonstration."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw_movies.csv"


def main():
    rng = np.random.default_rng(20261214)
    genres = ["Action", "Comedy", "Drama", "Animation", "Horror", "Sci-Fi", "Romance", "Adventure"]
    genre_budget = {"Action": 75, "Comedy": 28, "Drama": 22, "Animation": 65, "Horror": 14, "Sci-Fi": 80, "Romance": 18, "Adventure": 72}
    rows = []
    for i in range(1, 241):
        genre = genres[(i - 1) % len(genres)]
        year = int(rng.integers(2015, 2026))
        month = int(rng.integers(1, 13))
        day = int(rng.integers(1, 26))
        budget = max(3, rng.lognormal(np.log(genre_budget[genre]), 0.62))
        marketing = budget * rng.uniform(0.12, 0.55)
        audience = float(np.clip(rng.normal(6.5 + (genre in ["Animation", "Adventure"]) * .25, 1.15), 2.1, 9.4))
        critic = float(np.clip(audience * 9 + rng.normal(5, 12), 18, 98))
        season = 1.30 if month in (5, 6, 7, 11, 12) else 0.82 if month in (1, 2, 9) else 1.0
        genre_mult = {"Action": 2.7, "Comedy": 1.45, "Drama": 1.15, "Animation": 2.8, "Horror": 2.3, "Sci-Fi": 2.5, "Romance": 1.2, "Adventure": 2.6}[genre]
        gross = max(0.8, budget * genre_mult * season * (0.55 + audience / 10) * rng.lognormal(0, .58))
        domestic_share = rng.uniform(.25, .58)
        domestic = round(gross * domestic_share, 2)
        international = round(gross - domestic, 2)
        rows.append({
            "movie_id": f"M{i:04d}", "title": f"Sample Feature {i:03d}",
            "release_date": f"{year}-{month:02d}-{day:02d}", "genre": genre,
            "production_budget_usd_m": round(budget, 2), "marketing_budget_usd_m": round(marketing, 2),
            "domestic_gross_usd_m": domestic, "international_gross_usd_m": international,
            "worldwide_gross_usd_m": round(domestic + international, 2),
            "audience_rating": round(audience, 1), "critic_rating": round(critic, 1),
            "vote_count": int(rng.integers(150, 250000)), "runtime_minutes": int(rng.normal(112, 19)),
        })
    df = pd.DataFrame(rows)
    # Add a few realistic data-quality cases for the cleaning exercise.
    df.loc[7, "critic_rating"] = np.nan
    df.loc[31, "audience_rating"] = np.nan
    df.loc[54, "marketing_budget_usd_m"] = np.nan
    df.loc[89, "genre"] = ""
    df.loc[120, "runtime_minutes"] = np.nan
    OUT.parent.mkdir(exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Wrote {len(df)} synthetic records to {OUT}")

if __name__ == "__main__":
    main()
