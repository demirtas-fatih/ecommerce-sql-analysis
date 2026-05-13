"""
visualize.py
------------
Generates all analysis charts from SQL query results.
Outputs PNG files to output/charts/.

Author : Fatih Demirtas
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import pandas as pd
from pathlib import Path
from scripts.queries import (
    monthly_revenue, top_categories, review_distribution,
    delivery_by_state, payment_methods, order_value_segments, top_sellers
)

CHART_DIR = Path("output/charts")
CHART_DIR.mkdir(parents=True, exist_ok=True)

# ── Style ──────────────────────────────────────────────────────────────────────
BLUE     = "#2563EB"
TEAL     = "#0891B2"
CORAL    = "#E85D24"
PURPLE   = "#7C3AED"
GREEN    = "#16A34A"
GREY     = "#94A3B8"
BG       = "#F8FAFC"

plt.rcParams.update({
    "figure.facecolor":  BG,
    "axes.facecolor":    BG,
    "axes.spines.top":   False,
    "axes.spines.right": False,
    "axes.grid":         True,
    "grid.alpha":        0.3,
    "grid.linestyle":    "--",
    "font.family":       "DejaVu Sans",
    "axes.titlesize":    13,
    "axes.titleweight":  "bold",
    "axes.titlepad":     14,
})

def save(fig, name):
    p = CHART_DIR / name
    fig.savefig(p, dpi=150, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    print(f"   ✅ {name}")
    return p

# ── Chart 1: Monthly Revenue ───────────────────────────────────────────────────
def chart_monthly_revenue():
    df = monthly_revenue()
    df = df[df["month"] >= "2017-01"]   # trim sparse early months

    fig, ax1 = plt.subplots(figsize=(12, 4.5))
    ax2 = ax1.twinx()

    ax1.fill_between(df["month"], df["revenue"]/1000, alpha=0.15, color=BLUE)
    ax1.plot(df["month"], df["revenue"]/1000, color=BLUE, linewidth=2.2, marker="o", markersize=4)
    ax2.bar(df["month"], df["total_orders"], alpha=0.25, color=TEAL, width=0.6)

    ax1.set_title("Monthly Revenue & Order Volume (2017–2018)")
    ax1.set_ylabel("Revenue (R$ thousands)", color=BLUE)
    ax2.set_ylabel("Orders", color=TEAL)
    ax1.tick_params(axis="x", rotation=45)
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"R${v:.0f}K"))
    ax1.set_xlabel("")

    fig.tight_layout()
    return save(fig, "01_monthly_revenue.png")

# ── Chart 2: Top 10 Categories ─────────────────────────────────────────────────
def chart_top_categories():
    df = top_categories()

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(df["category"], df["total_revenue"]/1000, color=PURPLE, alpha=0.85)
    ax.bar_label(bars, labels=[f"R${v:.0f}K" for v in df["total_revenue"]/1000],
                 padding=4, fontsize=9, color=PURPLE)
    ax.set_title("Top 10 Product Categories by Revenue")
    ax.set_xlabel("Revenue (R$ thousands)")
    ax.invert_yaxis()
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"R${v:.0f}K"))
    fig.tight_layout()
    return save(fig, "02_top_categories.png")

# ── Chart 3: Review Score Distribution ─────────────────────────────────────────
def chart_reviews():
    df = review_distribution()
    colors = [CORAL if s < 4 else GREEN for s in df["score"]]

    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(df["score"].astype(int), df["count"], color=colors, alpha=0.88, width=0.6)
    ax.bar_label(bars, labels=[f"{v:,}" for v in df["count"]], padding=4, fontsize=10)
    ax.set_title("Customer Review Score Distribution")
    ax.set_xlabel("Review Score (1–5)")
    ax.set_ylabel("Number of Reviews")
    ax.set_xticks([1,2,3,4,5])
    fig.tight_layout()
    return save(fig, "03_review_distribution.png")

# ── Chart 4: Delivery Time by State ────────────────────────────────────────────
def chart_delivery():
    df = delivery_by_state()

    fig, ax = plt.subplots(figsize=(10, 5))
    colors = [CORAL if d > 20 else BLUE for d in df["avg_days"]]
    bars = ax.barh(df["state"], df["avg_days"], color=colors, alpha=0.85)
    ax.bar_label(bars, labels=[f"{v:.1f}d" for v in df["avg_days"]], padding=4, fontsize=9)
    ax.set_title("Average Delivery Time by State (top 15 slowest)")
    ax.set_xlabel("Average Days to Deliver")
    ax.invert_yaxis()
    ax.axvline(df["avg_days"].mean(), color=GREY, linestyle="--", linewidth=1.2, label="Average")
    ax.legend(framealpha=0)
    fig.tight_layout()
    return save(fig, "04_delivery_by_state.png")

# ── Chart 5: Payment Methods ───────────────────────────────────────────────────
def chart_payments():
    df = payment_methods()
    palette = [BLUE, TEAL, PURPLE, CORAL, GREEN]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

    wedges, texts, autotexts = ax1.pie(
        df["count"], labels=df["payment_type"],
        autopct="%1.1f%%", colors=palette[:len(df)],
        startangle=90, pctdistance=0.82
    )
    for t in autotexts:
        t.set_fontsize(9)
    ax1.set_title("Payment Method — Order Share")

    ax2.bar(df["payment_type"], df["total_value"]/1_000_000,
            color=palette[:len(df)], alpha=0.85)
    ax2.set_title("Payment Method — Total Value")
    ax2.set_ylabel("Total Value (R$ millions)")
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"R${v:.1f}M"))
    ax2.tick_params(axis="x", rotation=20)

    fig.tight_layout()
    return save(fig, "05_payment_methods.png")

# ── Chart 6: Order Value Segments ─────────────────────────────────────────────
def chart_segments():
    df = order_value_segments()

    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(df["segment"], df["orders"], color=TEAL, alpha=0.85, width=0.6)
    ax.bar_label(bars, labels=[f"{v:,}" for v in df["orders"]], padding=4, fontsize=10)
    ax.set_title("Order Value Segments")
    ax.set_xlabel("Order Value Bucket")
    ax.set_ylabel("Number of Orders")
    fig.tight_layout()
    return save(fig, "06_order_segments.png")

# ── Chart 7: Top Seller States ────────────────────────────────────────────────
def chart_sellers():
    df = top_sellers()

    fig, ax = plt.subplots(figsize=(9, 4.5))
    bars = ax.bar(df["seller_state"], df["total_revenue"]/1_000_000,
                  color=PURPLE, alpha=0.85)
    ax.bar_label(bars, labels=[f"R${v:.1f}M" for v in df["total_revenue"]/1_000_000],
                 padding=4, fontsize=9)
    ax.set_title("Top Seller States by Revenue")
    ax.set_xlabel("Seller State")
    ax.set_ylabel("Total Revenue (R$ millions)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v,_: f"R${v:.1f}M"))
    fig.tight_layout()
    return save(fig, "07_seller_states.png")


# ── Run all ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("📊 Generating charts...\n")
    chart_monthly_revenue()
    chart_top_categories()
    chart_reviews()
    chart_delivery()
    chart_payments()
    chart_segments()
    chart_sellers()
    print(f"\n✅ All charts saved → {CHART_DIR}")
