# Python Data Analysis — Sales Summary

A small data-analysis pipeline in pure Python: read a CSV, clean it, aggregate it, and report — a portfolio/practice project to demonstrate data fundamentals. The dataset is sample data created for this project.

## Topics Covered
- Reading CSV files with the `csv` module
- Data cleaning: detecting and skipping rows with missing/invalid values (and counting them, not hiding them)
- Type conversion and validation (text → `int`/`float`, range checks)
- Grouping and aggregation by category, month, and product
- Basic statistics with the `statistics` module: mean, median, max
- Writing a human-readable summary report to a file
- Testing aggregation logic with small in-memory datasets

## Tech Stack
- Python 3 standard library only (`csv`, `statistics`, `collections`)
- No pandas — the goal was to understand the steps a library would automate

## Project Structure
```
analysis.py          # load -> clean -> aggregate -> summarize
data/sales.csv       # 42-row sample dataset (with a few deliberate missing values)
test_analysis.py     # 6 tests for cleaning and aggregation
summary.txt          # generated report (created when you run analysis.py)
```

## How to Run
```bash
python3 analysis.py
python3 -m unittest test_analysis -v
```

## Example Output
Real output from `python3 analysis.py` on the bundled sample data:
```
=== Sales Summary (sample data) ===
Clean records analyzed: 38
Rows skipped (missing/invalid values): 4
Total revenue: $2,103.76
Average order revenue: $55.36
Median order revenue: $54.48
Largest single order: $89.97

Revenue by category:
  Fitness: $795.00 (12 orders, 44 items)
  Electronics: $680.25 (12 orders, 34 items)
  Home Office: $464.73 (7 orders, 15 items)
  Stationery: $163.78 (7 orders, 22 items)

Revenue by month:
  2026-01: $772.99 (14 orders)
  2026-02: $693.75 (13 orders)
  2026-03: $637.02 (11 orders)

Top products by revenue:
  1. Office Chair Cushion: $359.88
  2. Water Bottle: $319.00
  3. Resistance Bands: $300.00
```
Tests: `Ran 6 tests ... OK`

## Sample Findings (from the sample data only)
- Fitness is the top category by revenue in this sample, ahead of Electronics, even with the same number of orders — driven by higher quantities per order.
- Revenue declines month over month (Jan → Mar) in the sample, which in real data would be a prompt to check seasonality or data completeness before concluding anything.
- 4 of 42 rows (about 10%) had missing values — a reminder that reporting the skip count is part of honest analysis.

## What I Learned / Interview Talking Points
- Cleaning is not optional: quantity and price arrive as text, and missing values must be handled explicitly or they silently corrupt totals.
- Mean vs median: they are close here ($55.36 vs $54.48), which tells me order values aren't heavily skewed by a few huge orders.
- Grouping by a key and summing is the same idea in Python (`defaultdict`) and SQL (`GROUP BY`) — I built both versions in my projects and can compare them.
- This builds on my SQL and statistical data analysis coursework; the next step is doing the same workflow in pandas and adding charts.

## Future Improvements
- Rebuild with pandas and matplotlib charts
- Handle duplicate rows and outlier detection
- Accept the CSV path as a command-line argument
