
import pandas as pd
from pathlib import Path

# Find project folder
project_path = Path(__file__).resolve().parents[1]

# Define Silver and Gold paths
silver_path = project_path / "data" / "silver" / "retail_sales_silver.csv"
gold_folder = project_path / "data" / "gold"

# Create Gold folder if it doesn't exist
gold_folder.mkdir(parents=True, exist_ok=True)

# Read Silver data
df = pd.read_csv(silver_path)

print("SILVER DATA LOADED")
print("Total records:", len(df))


# --------------------------------
# 1. PRODUCT-WISE SALES SUMMARY
# --------------------------------

product_summary = (
    df.groupby("Product")
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Total_Amount", "sum"),
        Total_Orders=("Order_ID", "count")
    )
    .reset_index()
)

product_summary.to_csv(
    gold_folder / "product_sales_summary.csv",
    index=False
)


# --------------------------------
# 2. DAILY SALES SUMMARY
# --------------------------------

daily_summary = (
    df.groupby("Order_Date")
    .agg(
        Daily_Revenue=("Total_Amount", "sum"),
        Total_Orders=("Order_ID", "count")
    )
    .reset_index()
)

daily_summary.to_csv(
    gold_folder / "daily_sales_summary.csv",
    index=False
)


# --------------------------------
# DISPLAY RESULTS
# --------------------------------

print("\nPRODUCT SALES SUMMARY")
print(product_summary)

print("\nDAILY SALES SUMMARY")
print(daily_summary)

print("\nGOLD LAYER CREATED SUCCESSFULLY!")
