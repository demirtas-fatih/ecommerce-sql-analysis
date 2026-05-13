"""
main.py
-------
Run the full e-commerce analysis pipeline:
  1. Load CSVs → SQLite
  2. Run SQL queries
  3. Generate charts

Author : Fatih Demirtas
"""

from scripts.load_data import load_and_clean
from scripts import queries
from visualize import (
    chart_monthly_revenue, chart_top_categories, chart_reviews,
    chart_delivery, chart_payments, chart_segments, chart_sellers
)

if __name__ == "__main__":
    print("=" * 50)
    print("  Olist E-Commerce Analysis Pipeline")
    print("=" * 50 + "\n")

    # Step 1
    print("STEP 1 — Loading data into SQLite")
    print("-" * 40)
    load_and_clean()

    # Step 2
    print("\nSTEP 2 — Running SQL queries")
    print("-" * 40)
    print("Monthly revenue sample:")
    print(queries.monthly_revenue().tail(3).to_string(index=False))
    print("\nTop 3 categories:")
    print(queries.top_categories().head(3).to_string(index=False))
    print("\nPayment methods:")
    print(queries.payment_methods().to_string(index=False))

    # Step 3
    print("\nSTEP 3 — Generating charts")
    print("-" * 40)
    chart_monthly_revenue()
    chart_top_categories()
    chart_reviews()
    chart_delivery()
    chart_payments()
    chart_segments()
    chart_sellers()

    print("\n" + "=" * 50)
    print("  Pipeline complete!")
    print("  → Database : output/olist.db")
    print("  → Charts   : output/charts/")
    print("=" * 50)
