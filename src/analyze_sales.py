"""Retail sales analysis starter project.
Dataset is synthetic and intended for learning/interview demonstration.
Run: python src/analyze_sales.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "visualizations"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])

# 1) Basic data quality checks
print("Shape:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# 2) Business KPIs
total_revenue = df["net_sales"].sum()
total_orders = df["order_id"].nunique()
unique_customers = df["customer_id"].nunique()
average_order_value = total_revenue / total_orders if total_orders else 0
total_units = df["quantity"].sum()

print("\n--- BUSINESS KPIs ---")
print(f"Net sales: ₹{total_revenue:,.2f}")
print(f"Orders: {total_orders:,}")
print(f"Unique customers: {unique_customers:,}")
print(f"Average order value: ₹{average_order_value:,.2f}")
print(f"Units sold: {total_units:,}")

# 3) Aggregations
monthly = (df.assign(month=df["order_date"].dt.to_period("M").astype(str))
           .groupby("month", as_index=False)["net_sales"].sum())
region = (df.groupby("region", as_index=False)["net_sales"].sum()
          .sort_values("net_sales", ascending=False))
category = (df.groupby("category", as_index=False)["net_sales"].sum()
            .sort_values("net_sales", ascending=False))
top_products = (df.groupby("product", as_index=False)["net_sales"].sum()
                .sort_values("net_sales", ascending=False).head(10))

print("\nSales by region:\n", region.to_string(index=False))
print("\nSales by category:\n", category.to_string(index=False))
print("\nTop 10 products:\n", top_products.to_string(index=False))

# 4) Export summary tables
monthly.to_csv(OUT / "monthly_sales_summary.csv", index=False)
region.to_csv(OUT / "region_sales_summary.csv", index=False)
category.to_csv(OUT / "category_sales_summary.csv", index=False)

# 5) Visualizations
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(monthly["month"], monthly["net_sales"], marker="o")
ax.set(title="Monthly Net Sales", xlabel="Month", ylabel="Net sales (₹)")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(OUT / "monthly_sales_python.png", dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(region["region"], region["net_sales"])
ax.set(title="Net Sales by Region", ylabel="Net sales (₹)")
fig.tight_layout()
fig.savefig(OUT / "region_sales_python.png", dpi=150)
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(category["category"], category["net_sales"])
ax.set(title="Net Sales by Category", ylabel="Net sales (₹)")
ax.tick_params(axis="x", rotation=25)
fig.tight_layout()
fig.savefig(OUT / "category_sales_python.png", dpi=150)
plt.close(fig)

print("\nAnalysis complete. Check the visualizations/ folder.")
