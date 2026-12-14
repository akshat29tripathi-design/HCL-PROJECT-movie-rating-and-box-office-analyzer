# Power BI dashboard template guide

## Import

1. Open Power BI Desktop and select **Get data > Text/CSV**.
2. Select `data/cleaned_movies.csv` and load it as `Movies`.
3. Set `release_date` to Date, measures to Decimal Number, `vote_count` and `runtime_minutes` to Whole Number. Revenue and budgets are USD millions.
4. Add a visible note on the report: **Synthetic demonstration dataset; values are fictional.**

## Suggested measures (DAX)

```DAX
Movie Count = DISTINCTCOUNT(Movies[movie_id])
Worldwide Gross (USD m) = SUM(Movies[worldwide_gross_usd_m])
Average Audience Rating = AVERAGE(Movies[audience_rating])
Average Critic Rating = AVERAGE(Movies[critic_rating])
Average Production Budget (USD m) = AVERAGE(Movies[production_budget_usd_m])
Average ROI Multiple = AVERAGE(Movies[roi_multiple])
Rating-Gross Correlation = CORREL(Movies[audience_rating], Movies[worldwide_gross_usd_m])
```

ROI multiple is revenue less production budget divided by production budget; it is not profit and excludes marketing and other costs. Consider weighting rating summaries by vote count only if you explain that choice.

## Pages and visuals

- **Overview:** KPI cards for movie count, worldwide gross, average audience rating, average ROI multiple; yearly gross line chart.
- **Genre & Seasonality:** average gross and rating by genre; month by genre matrix; movie count alongside every average.
- **Ratings vs Revenue:** scatter plot with audience rating on X, worldwide gross on Y, title in details, genre in legend, and production budget as size. Use a logarithmic revenue axis if needed.
- **Film Detail:** searchable table with title, release date, genre, ratings, budget, gross, and ROI multiple.

Add slicers for release year, genre, and budget tier. Avoid implying causation from the scatter plot. Show USD millions in titles and axes.
