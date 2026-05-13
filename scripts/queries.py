"""
queries.py
----------
Business analysis queries using SQL on the Olist SQLite database.
Each function returns a pandas DataFrame ready for visualization.

Author : Fatih Demirtas
"""

import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("output/olist.db")


def get_conn():
    return sqlite3.connect(DB_PATH)


# ── 1. Monthly Revenue Trend ──────────────────────────────────────────────────
def monthly_revenue():
    sql = """
        SELECT
            o.order_year_month          AS month,
            COUNT(DISTINCT o.order_id)  AS total_orders,
            ROUND(SUM(p.total_payment), 2) AS revenue
        FROM orders o
        JOIN payments p ON o.order_id = p.order_id
        GROUP BY o.order_year_month
        ORDER BY o.order_year_month
    """
    return pd.read_sql(sql, get_conn())


# ── 2. Top 10 Product Categories by Revenue ───────────────────────────────────
def top_categories():
    sql = """
        SELECT
            pr.category,
            COUNT(DISTINCT oi.order_id)      AS total_orders,
            ROUND(SUM(oi.price), 2)          AS total_revenue,
            ROUND(AVG(oi.price), 2)          AS avg_price
        FROM order_items oi
        JOIN products pr ON oi.product_id = pr.product_id
        WHERE pr.category != 'unknown'
        GROUP BY pr.category
        ORDER BY total_revenue DESC
        LIMIT 10
    """
    return pd.read_sql(sql, get_conn())


# ── 3. Customer Review Score Distribution ─────────────────────────────────────
def review_distribution():
    sql = """
        SELECT
            ROUND(review_score) AS score,
            COUNT(*)            AS count
        FROM reviews
        GROUP BY ROUND(review_score)
        ORDER BY score
    """
    return pd.read_sql(sql, get_conn())


# ── 4. Average Delivery Time by State ─────────────────────────────────────────
def delivery_by_state():
    sql = """
        SELECT
            c.customer_state                    AS state,
            ROUND(AVG(o.days_to_deliver), 1)    AS avg_days,
            COUNT(*)                            AS total_orders
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        WHERE o.days_to_deliver IS NOT NULL
          AND o.days_to_deliver BETWEEN 1 AND 60
        GROUP BY c.customer_state
        HAVING total_orders > 50
        ORDER BY avg_days DESC
        LIMIT 15
    """
    return pd.read_sql(sql, get_conn())


# ── 5. Payment Method Share ───────────────────────────────────────────────────
def payment_methods():
    sql = """
        SELECT
            payment_type,
            COUNT(*)                        AS count,
            ROUND(SUM(total_payment), 2)    AS total_value
        FROM payments
        GROUP BY payment_type
        ORDER BY count DESC
    """
    return pd.read_sql(sql, get_conn())


# ── 6. Top 10 Sellers by Revenue ─────────────────────────────────────────────
def top_sellers():
    sql = """
        SELECT
            s.seller_state,
            COUNT(DISTINCT oi.order_id)     AS total_orders,
            ROUND(SUM(oi.price), 2)         AS total_revenue,
            ROUND(AVG(r.review_score), 2)   AS avg_review
        FROM order_items oi
        JOIN sellers s   ON oi.seller_id   = s.seller_id
        JOIN reviews r   ON oi.order_id    = r.order_id
        GROUP BY s.seller_state
        ORDER BY total_revenue DESC
        LIMIT 10
    """
    return pd.read_sql(sql, get_conn())


# ── 7. Order Value Segments (RFM-lite) ────────────────────────────────────────
def order_value_segments():
    sql = """
        SELECT
            CASE
                WHEN total_payment < 50   THEN '< R$50'
                WHEN total_payment < 150  THEN 'R$50–150'
                WHEN total_payment < 300  THEN 'R$150–300'
                WHEN total_payment < 500  THEN 'R$300–500'
                ELSE '> R$500'
            END AS segment,
            COUNT(*) AS orders
        FROM payments
        GROUP BY segment
        ORDER BY MIN(total_payment)
    """
    return pd.read_sql(sql, get_conn())


if __name__ == "__main__":
    print("Running all queries...\n")
    print("Monthly revenue:\n", monthly_revenue().head())
    print("\nTop categories:\n", top_categories().head())
    print("\nReview distribution:\n", review_distribution())
    print("\nDelivery by state:\n", delivery_by_state().head())
    print("\nPayment methods:\n", payment_methods())
    print("\nTop sellers:\n", top_sellers().head())
    print("\nOrder segments:\n", order_value_segments())
    print("\n✅ All queries OK")
