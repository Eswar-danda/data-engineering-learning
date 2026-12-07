
import pandas as pd
import psycopg2
from pathlib import Path
from getpass import getpass

# --------------------------------
# 1. PROJECT PATHS
# --------------------------------

project_path = Path(__file__).resolve().parents[1]

gold_folder = project_path / "data" / "gold"

product_file = gold_folder / "product_sales_summary.csv"
daily_file = gold_folder / "daily_sales_summary.csv"


# --------------------------------
# 2. READ GOLD CSV FILES
# --------------------------------

product_df = pd.read_csv(product_file)
daily_df = pd.read_csv(daily_file)

print("GOLD CSV FILES READ SUCCESSFULLY")


# --------------------------------
# 3. CONNECT TO POSTGRESQL
# --------------------------------

password = getpass("Enter PostgreSQL password: ")

connection = psycopg2.connect(
    host="127.0.0.1",
    port="5432",
    database="sql_practice",
    user="postgres",
    password=password
)

cursor = connection.cursor()

print("POSTGRESQL CONNECTION SUCCESSFUL")


try:
    # --------------------------------
    # 4. LOAD PRODUCT SUMMARY
    # --------------------------------

    cursor.execute("TRUNCATE TABLE product_sales_summary")

    product_records = [
        (
            row.Product,
            int(row.Total_Quantity),
            float(row.Total_Revenue),
            int(row.Total_Orders)
        )
        for row in product_df.itertuples(index=False)
    ]

    cursor.executemany(
        """
        INSERT INTO product_sales_summary
        (product, total_quantity, total_revenue, total_orders)
        VALUES (%s, %s, %s, %s)
        """,
        product_records
    )

    # --------------------------------
    # 5. LOAD DAILY SUMMARY
    # --------------------------------

    cursor.execute("TRUNCATE TABLE daily_sales_summary")

    daily_records = [
        (
            pd.to_datetime(row.Order_Date).date(),
            float(row.Daily_Revenue),
            int(row.Total_Orders)
        )
        for row in daily_df.itertuples(index=False)
    ]

    cursor.executemany(
        """
        INSERT INTO daily_sales_summary
        (order_date, daily_revenue, total_orders)
        VALUES (%s, %s, %s)
        """,
        daily_records
    )

    # Save both table loads together
    connection.commit()

    print("\nPRODUCT RECORDS LOADED:", len(product_records))
    print("DAILY RECORDS LOADED:", len(daily_records))
    print("\nGOLD DATA LOADED INTO POSTGRESQL SUCCESSFULLY!")

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()
    print("POSTGRESQL CONNECTION CLOSED")
