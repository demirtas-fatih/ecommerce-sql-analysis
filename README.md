# 🛒 E-Commerce Sales Analysis with SQL & Python

End-to-end analysis of the **Olist Brazilian E-Commerce** dataset (100k+ real orders) using Python, SQL, and data visualization. Covers revenue trends, product performance, delivery efficiency, and customer behavior.

> **Skills demonstrated:** SQL (JOIN, GROUP BY, window functions) · Python (pandas) · Data visualization (seaborn, matplotlib) · SQLite · Jupyter

---

## 📸 Analysis Preview

![Monthly Revenue](screenshots/01_monthly_revenue.png)
*Monthly Revenue & Order Volume (2017–2018) — Black Friday peak clearly visible in Nov 2017*

![Top Categories](screenshots/02_top_categories.png)
*Top 10 Product Categories by Revenue — Health & Beauty leads*

![Review Distribution](screenshots/03_review_distribution.png)
*Customer Review Score Distribution — majority of customers rate 5 stars*

![Delivery Time](screenshots/04_delivery_by_state.png)
*Average Delivery Time by State — significant regional differences across Brazil*

---

## 📊 Key Findings

| Insight | Value |
|---------|-------|
| Total orders analyzed | ~97,000 |
| Top category by revenue | Health & Beauty |
| Most common payment method | Credit card (74%) |
| Average delivery time | ~12 days |
| Peak sales month | Nov 2017 (Black Friday) |

---

## 🗂️ Project Structure

```
ecommerce-sql-analysis/
│
├── data/                          # Raw Kaggle CSV files (not in repo)
├── scripts/
│   ├── load_data.py               # ETL: CSV → SQLite
│   └── queries.py                 # All SQL analysis queries
├── output/
│   └── charts/                    # Generated PNG charts
├── screenshots/                   # Analysis previews
├── visualize.py                   # Chart generation
├── main.py                        # Run full pipeline
├── requirements.txt
└── README.md
```

---

## 🔍 Analysis Questions

1. **Revenue trend** — How did monthly revenue evolve over 2017–2018?
2. **Top categories** — Which product categories generate the most revenue?
3. **Customer satisfaction** — How are review scores distributed?
4. **Delivery efficiency** — Which Brazilian states have the longest delivery times?
5. **Payment behavior** — How do customers prefer to pay?
6. **Order value segments** — What is the order value distribution?
7. **Seller performance** — Which seller states dominate revenue?

---

## 💡 Sample SQL Query

```sql
-- Top 10 product categories by revenue
SELECT
    pr.category,
    COUNT(DISTINCT oi.order_id)   AS total_orders,
    ROUND(SUM(oi.price), 2)       AS total_revenue,
    ROUND(AVG(oi.price), 2)       AS avg_price
FROM order_items oi
JOIN products pr ON oi.product_id = pr.product_id
WHERE pr.category != 'unknown'
GROUP BY pr.category
ORDER BY total_revenue DESC
LIMIT 10;
```

---

## ⚡ Quick Start

```bash
# 1. Clone & install
git clone https://github.com/demirtas-fatih/ecommerce-sql-analysis.git
cd ecommerce-sql-analysis
pip install -r requirements.txt

# 2. Download data from Kaggle
# https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
# Place CSV files in data/

# 3. Run the full pipeline
python3 main.py
```

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)

---

## 📦 Dataset

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) — Kaggle

~100k orders from 2016–2018, 9 relational tables covering orders, products, customers, sellers, payments, and reviews.

---

## 👤 Author

**Fatih Demirtas** — Data Analyst & BI Specialist
📍 Bamberg, Germany
🔗 [LinkedIn](https://www.linkedin.com/in/fatih-demirtas47/) · [Portfolio](https://demirtas-fatih.github.io/demirtas-fatih/)
