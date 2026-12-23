"""Tests for analysis.py aggregation and cleaning logic.

Run with:  python3 -m unittest test_analysis -v
"""

import unittest

from analysis import clean_rows, load_records, summarize, top_products, totals_by

RAW_ROWS = [
    {"date": "2026-01-05", "product": "Mouse", "category": "Electronics",
     "quantity": "2", "unit_price": "10.00"},   # revenue 20
    {"date": "2026-01-20", "product": "Mouse", "category": "Electronics",
     "quantity": "1", "unit_price": "10.00"},   # revenue 10
    {"date": "2026-02-02", "product": "Notebook", "category": "Stationery",
     "quantity": "4", "unit_price": "5.00"},    # revenue 20
    {"date": "2026-02-03", "product": "Broken", "category": "Stationery",
     "quantity": "", "unit_price": "5.00"},     # skipped: missing quantity
    {"date": "2026-02-04", "product": "NoCat", "category": "",
     "quantity": "1", "unit_price": "9.99"},    # skipped: missing category
]


class TestCleanRows(unittest.TestCase):
    def test_skips_missing_values_and_computes_revenue(self):
        records, skipped = clean_rows(RAW_ROWS)
        self.assertEqual(len(records), 3)
        self.assertEqual(skipped, 2)
        self.assertEqual(records[0]["revenue"], 20.0)
        self.assertEqual(records[0]["month"], "2026-01")


class TestAggregation(unittest.TestCase):
    def setUp(self):
        self.records, _ = clean_rows(RAW_ROWS)

    def test_totals_by_category(self):
        totals = totals_by(self.records, "category")
        self.assertEqual(totals["Electronics"]["revenue"], 30.0)
        self.assertEqual(totals["Electronics"]["orders"], 2)
        self.assertEqual(totals["Stationery"]["quantity"], 4)
        # Highest revenue group comes first.
        self.assertEqual(list(totals)[0], "Electronics")

    def test_totals_by_month(self):
        totals = totals_by(self.records, "month")
        self.assertEqual(totals["2026-01"]["revenue"], 30.0)
        self.assertEqual(totals["2026-02"]["revenue"], 20.0)

    def test_top_products(self):
        self.assertEqual(
            top_products(self.records, limit=2),
            [("Mouse", 30.0), ("Notebook", 20.0)],
        )

    def test_summarize_mentions_totals(self):
        text = summarize(self.records, skipped=2)
        self.assertIn("Total revenue: $50.00", text)
        self.assertIn("Rows skipped", text)


class TestSampleCsv(unittest.TestCase):
    def test_bundled_csv_loads_with_some_skips(self):
        records, skipped = load_records()
        self.assertGreater(len(records), 30)
        self.assertEqual(skipped, 4)  # deliberate missing values in sample


if __name__ == "__main__":
    unittest.main()
