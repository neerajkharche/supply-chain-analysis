"""
03_visualization.py
Creates presentation-ready EDA charts using Matplotlib.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cleaned" / "DataCo_SupplyChain_Final_Cleaned.csv"
OUT = ROOT / "reports" / "visualizations"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA, low_memory=False)
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

# 1. Monthly sales
monthly = df.groupby(df["Order_Date"].dt.to_period("M"))["Sales"].sum()
plt.figure(figsize=(12,5))
monthly.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(OUT/"01_monthly_sales.png", dpi=150)
plt.close()

# 2. Category sales
category = df.groupby("Category_Name")["Sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,6))
category.sort_values().plot(kind="barh")
plt.title("Top 10 Categories by Sales")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig(OUT/"02_top_categories_sales.png", dpi=150)
plt.close()

# 3. Shipping-mode late rate
shipping = df.groupby("Shipping_Mode")["Late_Delivery_Risk"].mean().mul(100)
plt.figure(figsize=(9,5))
shipping.sort_values().plot(kind="bar")
plt.title("Late Delivery Rate by Shipping Mode")
plt.xlabel("Shipping Mode")
plt.ylabel("Late Delivery %")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUT/"03_late_delivery_by_shipping_mode.png", dpi=150)
plt.close()

# 4. Market sales
market = df.groupby("Market")["Sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(9,5))
market.plot(kind="bar")
plt.title("Sales by Market")
plt.xlabel("Market")
plt.ylabel("Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUT/"04_sales_by_market.png", dpi=150)
plt.close()

# 5. Discount vs profit
sample = df[["Order_Item_Discount_Rate","Order_Profit_Per_Order"]].dropna()
plt.figure(figsize=(9,6))
plt.scatter(sample["Order_Item_Discount_Rate"], sample["Order_Profit_Per_Order"], alpha=0.25)
plt.title("Discount Rate vs Order Profit")
plt.xlabel("Discount Rate")
plt.ylabel("Profit per Order")
plt.tight_layout()
plt.savefig(OUT/"05_discount_vs_profit.png", dpi=150)
plt.close()

print("Charts saved to:", OUT)
