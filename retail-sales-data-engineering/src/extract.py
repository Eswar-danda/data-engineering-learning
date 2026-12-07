
import pandas as pd
from pathlib import Path

# STEP 1: Find project folder
project_path = Path(__file__).resolve().parents[1]

# STEP 2: Define source Excel file
source_path = project_path / "data" / "input" / "retail_sales.xlsx"

# STEP 3: Read Excel data
sales_df = pd.read_excel(source_path)

print("Excel file successfully read!")
print("Total Records:", len(sales_df))

# STEP 4: Define Bronze destination
bronze_path = project_path / "data" / "bronze" / "retail_sales_bronze.csv"

# STEP 5: Store raw data in Bronze
sales_df.to_csv(bronze_path, index=False)

print("\nData successfully stored in Bronze Layer!")
print("Bronze File Location:", bronze_path)

# STEP 6: Verify stored data
bronze_df = pd.read_csv(bronze_path)

print("\nBronze Layer Data:")
print(bronze_df)

print("\nTotal Bronze Records:", len(bronze_df))
