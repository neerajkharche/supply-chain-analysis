"""
01_data_cleaning.py
DataCo Supply Chain - reproducible cleaning pipeline.

Run from the project root:
    python python/01_data_cleaning.py
"""

from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "DataCoSupplyChainDataset.csv"
OUT_DIR = ROOT / "data" / "cleaned"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT = OUT_DIR / "DataCo_SupplyChain_Final_Cleaned.csv"

df = pd.read_csv(RAW, encoding="latin1", low_memory=False)

rename_map = {
    "Order Id":"Order_ID", "Order Item Id":"Order_Item_ID",
    "Order Customer Id":"Order_Customer_ID", "order date (DateOrders)":"Order_Date",
    "Order Status":"Order_Status", "Days for shipping (real)":"Days_Shipping_Real",
    "Days for shipment (scheduled)":"Days_Shipping_Scheduled", "Benefit per order":"Benefit_Per_Order",
    "Sales per customer":"Sales_Per_Customer", "Delivery Status":"Delivery_Status",
    "Late_delivery_risk":"Late_Delivery_Risk", "Category Id":"Category_ID",
    "Category Name":"Category_Name", "Customer City":"Customer_City",
    "Customer Country":"Customer_Country", "Customer Email":"Customer_Email",
    "Customer Fname":"Customer_Fname", "Customer Id":"Customer_ID",
    "Customer Lname":"Customer_Lname", "Customer Password":"Customer_Password",
    "Customer Segment":"Customer_Segment", "Customer State":"Customer_State",
    "Customer Street":"Customer_Street", "Customer Zipcode":"Customer_Zipcode",
    "Department Id":"Department_ID", "Department Name":"Department_Name",
    "Order City":"Order_City", "Order Country":"Order_Country",
    "Order Item Cardprod Id":"Order_Item_Cardprod_ID",
    "Order Item Discount":"Order_Item_Discount",
    "Order Item Discount Rate":"Order_Item_Discount_Rate",
    "Order Item Product Price":"Order_Item_Product_Price",
    "Order Item Profit Ratio":"Order_Item_Profit_Ratio",
    "Order Item Quantity":"Order_Item_Quantity", "Order Item Total":"Order_Item_Total",
    "Order Profit Per Order":"Order_Profit_Per_Order", "Order Region":"Order_Region",
    "Order State":"Order_State", "Order Zipcode":"Order_Zipcode",
    "Product Card Id":"Product_Card_ID", "Product Category Id":"Product_Category_ID",
    "Product Description":"Product_Description", "Product Image":"Product_Image",
    "Product Name":"Product_Name", "Product Price":"Product_Price",
    "Product Status":"Product_Status", "shipping date (DateOrders)":"Shipping_Date",
    "Shipping Mode":"Shipping_Mode"
}
df.rename(columns=rename_map, inplace=True)

for col in ["Order_Date", "Shipping_Date"]:
    if col in df:
        df[col] = pd.to_datetime(df[col], errors="coerce")

numeric_cols = [
    "Sales","Sales_Per_Customer","Order_Item_Quantity","Order_Item_Total",
    "Order_Item_Discount","Order_Item_Discount_Rate","Benefit_Per_Order",
    "Order_Profit_Per_Order","Order_Item_Profit_Ratio","Days_Shipping_Real",
    "Days_Shipping_Scheduled","Product_Price","Order_Item_Product_Price",
    "Latitude","Longitude","Late_Delivery_Risk"
]
for col in numeric_cols:
    if col in df:
        df[col] = pd.to_numeric(df[col], errors="coerce")

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype("string").str.strip()

df.replace({"": pd.NA, "NULL": pd.NA, "null": pd.NA, "N/A": pd.NA, "n/a": pd.NA}, inplace=True)
df.drop_duplicates(inplace=True)

# Remove fields that have no analytical value / are unsuitable for analytics.
remove_cols = [
    "Customer_Password",   # sensitive credential
    "Order_Zipcode",       # 86.24% missing
    "Product_Description", # 100% missing
    "Customer_Email",      # one unique value + PII
    "Product_Status"       # constant field
]
df.drop(columns=[c for c in remove_cols if c in df.columns], inplace=True)

df["Shipping_Days_Variance"] = (
    df["Days_Shipping_Real"] - df["Days_Shipping_Scheduled"]
)
df["Profit_Margin"] = (
    df["Order_Profit_Per_Order"] / df["Sales"].replace(0, np.nan)
)
df["Net_Sales_After_Discount"] = df["Sales"] - df["Order_Item_Discount"]

df.to_csv(OUT, index=False, encoding="utf-8-sig")
print(f"Saved {len(df):,} rows x {len(df.columns)} columns -> {OUT}")
