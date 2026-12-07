
import pandas as pd
from pathlib import Path

# STEP 1: Find project folder
project_path = Path(__file__).resolve().parents[1]

# STEP 2: Read Bronze data
bronze_path = project_path / "data" / "bronze" / "retail_sales_bronze.csv"

sales_df = pd.read_csv(bronze_path)

# STEP 3: Standardize column names
sales_df.columns = sales_df.columns.str.strip()

sales_df = sales_df.rename(columns={
    "order_id": "Order_ID"
})

print("BRONZE DATA LOADED")
print("Records before cleaning:", len(sales_df))

# STEP 4: Remove duplicate orders
sales_df = sales_df.drop_duplicates(subset=["Order_ID"])

# STEP 5: Remove records with missing important values
required_columns = [
    "Order_ID",
    "Order_Date",
    "Customer_ID",
    "Product",
    "Quantity",
    "Unit_Price"
]

sales_df = sales_df.dropna(subset=required_columns)

# STEP 6: Convert data types
sales_df["Order_ID"] = pd.to_numeric(
    sales_df["Order_ID"], errors="coerce"
)

sales_df["Quantity"] = pd.to_numeric(
    sales_df["Quantity"], errors="coerce"
)

sales_df["Unit_Price"] = pd.to_numeric(
    sales_df["Unit_Price"], errors="coerce"
)

sales_df["Order_Date"] = pd.to_datetime(
    sales_df["Order_Date"], errors="coerce"
)

# STEP 7: Remove invalid records
sales_df = sales_df.dropna(
    subset=["Order_ID", "Order_Date", "Quantity", "Unit_Price"]
)

sales_df = sales_df[
    (sales_df["Quantity"] > 0) &
    (sales_df["Unit_Price"] >= 0)
].copy()

# STEP 8: Recalculate Total Amount
sales_df["Total_Amount"] = (
    sales_df["Quantity"] * sales_df["Unit_Price"]
)

# STEP 9: Save cleaned data in Silver
silver_path = project_path / "data" / "silver" / "retail_sales_silver.csv"

sales_df.to_csv(silver_path, index=False)

# STEP 10: Display results
print("\nSILVER DATA CREATED")
print("Records after cleaning:", len(sales_df))
print("Total Sales:", sales_df["Total_Amount"].sum())

print("\nCleaned Data:")
print(sales_df)

print("\nSilver file saved at:", silver_path)
