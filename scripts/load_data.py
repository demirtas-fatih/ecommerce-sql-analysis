"""
load_data.py
------------
Reads all Olist CSV files, cleans them, and loads into a SQLite database.

Author : Fatih Demirtas
"""

import pandas as pd
import sqlite3
from pathlib import Path
import warnings
warnings.filterwarnings("ignore")

DATA_DIR = Path("data")
DB_PATH  = Path("output/olist.db")
DB_PATH.parent.mkdir(exist_ok=True)

def load_and_clean():
    print("📂 Loading CSV files...\n")

    # ── Orders ────────────────────────────────────────────────────────────────
    orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv", parse_dates=[
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ])
    orders = orders[orders["order_status"] == "delivered"].dropna(
        subset=["order_delivered_customer_date"]
    )
    orders["days_to_deliver"] = (
        orders["order_delivered_customer_date"] - orders["order_purchase_timestamp"]
    ).dt.days
    orders["order_year_month"] = orders["order_purchase_timestamp"].dt.to_period("M").astype(str)
    print(f"   ✅ orders          : {len(orders):,} rows")

    # ── Order Items ───────────────────────────────────────────────────────────
    items = pd.read_csv(DATA_DIR / "olist_order_items_dataset.csv")
    print(f"   ✅ order_items     : {len(items):,} rows")

    # ── Products ──────────────────────────────────────────────────────────────
    products = pd.read_csv(DATA_DIR / "olist_products_dataset.csv")
    cat_trans = pd.read_csv(DATA_DIR / "product_category_name_translation.csv")
    products = products.merge(cat_trans, on="product_category_name", how="left")
    products["category"] = products["product_category_name_english"].fillna("unknown")
    print(f"   ✅ products        : {len(products):,} rows")

    # ── Customers ─────────────────────────────────────────────────────────────
    customers = pd.read_csv(DATA_DIR / "olist_customers_dataset.csv")
    print(f"   ✅ customers       : {len(customers):,} rows")

    # ── Payments ──────────────────────────────────────────────────────────────
    payments = pd.read_csv(DATA_DIR / "olist_order_payments_dataset.csv")
    payments_agg = (
        payments.groupby("order_id")
        .agg(total_payment=("payment_value", "sum"),
             payment_installments=("payment_installments", "max"),
             payment_type=("payment_type", "first"))
        .reset_index()
    )
    print(f"   ✅ payments        : {len(payments_agg):,} rows (aggregated)")

    # ── Reviews ───────────────────────────────────────────────────────────────
    reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")
    reviews_agg = (
        reviews.groupby("order_id")
        .agg(review_score=("review_score", "mean"))
        .reset_index()
    )
    print(f"   ✅ reviews         : {len(reviews_agg):,} rows (aggregated)")

    # ── Sellers ───────────────────────────────────────────────────────────────
    sellers = pd.read_csv(DATA_DIR / "olist_sellers_dataset.csv")
    print(f"   ✅ sellers         : {len(sellers):,} rows")

    # ── Write to SQLite ───────────────────────────────────────────────────────
    print(f"\n💾 Writing to SQLite → {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)

    tables = {
        "orders":       orders,
        "order_items":  items,
        "products":     products,
        "customers":    customers,
        "payments":     payments_agg,
        "reviews":      reviews_agg,
        "sellers":      sellers,
    }

    for name, df in tables.items():
        df.to_sql(name, conn, if_exists="replace", index=False)
        print(f"   → {name:<15} {len(df):>7,} rows")

    conn.close()
    print(f"\n✅ Database ready: {DB_PATH}")
    return DB_PATH

if __name__ == "__main__":
    load_and_clean()
