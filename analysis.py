"""Sales data analysis using only the Python standard library.

Reads data/sales.csv (sample data created for this portfolio
project), cleans rows with missing values, and reports totals by
category and by month, top products, and basic statistics.
The summary is printed and also written to summary.txt.

Run with:  python3 analysis.py
"""

import csv
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
DEFAULT_CSV = HERE / "data" / "sales.csv"


def clean_rows(raw_rows):
    """Convert raw CSV dicts into typed records, skipping bad rows.

    A row is skipped (and counted) if category, quantity, or
    unit_price is missing or not a valid number. Returns
    (clean_records, skipped_count). Each record gains a computed
    "revenue" = quantity * unit_price and a "month" like "2026-01".
    """
    records = []
    skipped = 0
    for row in raw_rows:
        try:
            category = (row.get("category") or "").strip()
            product = (row.get("product") or "").strip()
            date = (row.get("date") or "").strip()
            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])
            if not category or not product or len(date) < 7:
                raise ValueError("missing text field")
            if quantity <= 0 or unit_price < 0:
                raise ValueError("quantity/price out of range")
        except (KeyError, TypeError, ValueError):
            skipped += 1
            continue
        records.append(
            {
                "date": date,
                "month": date[:7],  # "2026-01-15" -> "2026-01"
                "product": product,
                "category": category,
                "quantity": quantity,
                "unit_price": unit_price,
                "revenue": round(quantity * unit_price, 2),
            }
        )
    return records, skipped


def load_records(path=DEFAULT_CSV):
    """Read a CSV file and return (clean_records, skipped_count)."""
    with open(path, newline="", encoding="utf-8") as handle:
        return clean_rows(list(csv.DictReader(handle)))


def totals_by(records, key):
    """Group records by a field and sum revenue + quantity per group.

    Returns a dict like {"Electronics": {"revenue": 123.4,
    "quantity": 10, "orders": 4}, ...} sorted by revenue, highest first.
    """
    groups = defaultdict(lambda: {"revenue": 0.0, "quantity": 0, "orders": 0})
    for record in records:
        group = groups[record[key]]
        group["revenue"] += record["revenue"]
        group["quantity"] += record["quantity"]
        group["orders"] += 1
    for group in groups.values():
        group["revenue"] = round(group["revenue"], 2)
    return dict(
        sorted(groups.items(), key=lambda item: item[1]["revenue"], reverse=True)
    )


def top_products(records, limit=3):
    """Return the top products by revenue as (product, revenue) pairs."""
    by_product = totals_by(records, "product")
    return [
        (product, stats["revenue"])
        for product, stats in list(by_product.items())[:limit]
    ]


def summarize(records, skipped):
    """Build the full text summary report."""
    revenues = [record["revenue"] for record in records]
    total_revenue = round(sum(revenues), 2)
    lines = []
    lines.append("=== Sales Summary (sample data) ===")
    lines.append(f"Clean records analyzed: {len(records)}")
    lines.append(f"Rows skipped (missing/invalid values): {skipped}")
    lines.append(f"Total revenue: ${total_revenue:,.2f}")
    lines.append(f"Average order revenue: ${statistics.mean(revenues):,.2f}")
    lines.append(f"Median order revenue: ${statistics.median(revenues):,.2f}")
    lines.append(f"Largest single order: ${max(revenues):,.2f}")

    lines.append("\nRevenue by category:")
    for category, stats in totals_by(records, "category").items():
        lines.append(
            f"  {category}: ${stats['revenue']:,.2f} "
            f"({stats['orders']} orders, {stats['quantity']} items)"
        )

    lines.append("\nRevenue by month:")
    for month, stats in sorted(totals_by(records, "month").items()):
        lines.append(
            f"  {month}: ${stats['revenue']:,.2f} ({stats['orders']} orders)"
        )

    lines.append("\nTop products by revenue:")
    for rank, (product, revenue) in enumerate(top_products(records), start=1):
        lines.append(f"  {rank}. {product}: ${revenue:,.2f}")

    return "\n".join(lines)


def main():
    records, skipped = load_records()
    if not records:
        print("No clean records found — check the CSV file.")
        return 1
    summary = summarize(records, skipped)
    print(summary)
    (HERE / "summary.txt").write_text(summary + "\n", encoding="utf-8")
    print("\nSummary also written to summary.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
