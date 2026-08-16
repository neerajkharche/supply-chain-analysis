"""
02_eda.py
Exploratory Data Analysis for the final cleaned DataCo dataset.
"""

from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cleaned" / "DataCo_SupplyChain_Final_Cleaned.csv"
REPORT = ROOT / "reports"
REPORT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, low_memory=False)
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

print("\nDATASET SHAPE:", df.shape)
print("\nMISSING VALUES:")
print(df.isna().sum().sort_values(ascending=False).head(20))
print("\nDUPLICATES:", df.duplicated().sum())

print("\nNUMERIC SUMMARY:")
print(df.select_dtypes(include=np.number).describe().T)

# Monthly performance
monthly = (
    df.groupby(df["Order_Date"].dt.to_period("M"))
      .agg(Sales=("Sales","sum"),
           Profit=("Order_Profit_Per_Order","sum"),
           Orders=("Order_ID","nunique"),
           Units=("Order_Item_Quantity","sum"))
      .reset_index()
)
monthly["Order_Date"] = monthly["Order_Date"].astype(str)
monthly.to_csv(REPORT / "monthly_performance.csv", index=False)

# Category performance
category = (
    df.groupby("Category_Name")
      .agg(Sales=("Sales","sum"),
           Profit=("Order_Profit_Per_Order","sum"),
           Units=("Order_Item_Quantity","sum"),
           Orders=("Order_ID","nunique"))
      .sort_values("Sales", ascending=False)
      .reset_index()
)
category.to_csv(REPORT / "category_performance.csv", index=False)

# Shipping mode
shipping = (
    df.groupby("Shipping_Mode")
      .agg(Orders=("Order_ID","nunique"),
           Avg_Actual_Days=("Days_Shipping_Real","mean"),
           Avg_Scheduled_Days=("Days_Shipping_Scheduled","mean"),
           Late_Rate=("Late_Delivery_Risk","mean"))
      .reset_index()
)
shipping["Late_Rate"] *= 100
shipping.to_csv(REPORT / "shipping_performance.csv", index=False)

# Customer segment
segment = (
    df.groupby("Customer_Segment")
      .agg(Customers=("Customer_ID","nunique"),
           Orders=("Order_ID","nunique"),
           Sales=("Sales","sum"),
           Profit=("Order_Profit_Per_Order","sum"))
      .reset_index()
)
segment.to_csv(REPORT / "customer_segment_performance.csv", index=False)

print("\nEDA reports saved to:", REPORT)
