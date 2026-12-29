
import pandas as pd
import mysql.connector

# STEP 1: Read the cleaned CSV file

file_path = r"C:\Users\DELL\OneDrive\Desktop\Beauty_Product_Pricing_Analytics\data\cleaned\cosmetics_cleaned.csv"

df = pd.read_csv(file_path)

print("CSV rows:", len(df))
print("CSV columns:", len(df.columns))


# STEP 2: Connect to MySQL

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Tanishka@2005",
    database="beauty_product_analytics",
    port=3306
)

cursor = connection.cursor()

print("MySQL connection successful!")


# STEP 3: Create a fresh table

cursor.execute("DROP TABLE IF EXISTS cosmetics_products_fixed")

cursor.execute("""
CREATE TABLE cosmetics_products_fixed (
    product_name TEXT,
    website TEXT,
    country TEXT,
    category TEXT,
    subcategory TEXT,
    `title-href` TEXT,
    price DOUBLE,
    brand TEXT,
    ingredients TEXT,
    form TEXT,
    `type` TEXT,
    color TEXT,
    size VARCHAR(100),
    rating DOUBLE,
    noofratings INT,
    rating_original TEXT
)
""")

print("New MySQL table created!")


# STEP 4: Handle missing values

df = df.astype(object).where(pd.notna(df), None)


# STEP 5: Prepare SQL insert query

columns = ", ".join(f"`{col}`" for col in df.columns)

placeholders = ", ".join(["%s"] * len(df.columns))

query = f"""
INSERT INTO cosmetics_products_fixed ({columns})
VALUES ({placeholders})
"""


# STEP 6: Import records in batches

batch_size = 500

for start in range(0, len(df), batch_size):

    batch = df.iloc[start:start + batch_size]

    values = [
        tuple(row)
        for row in batch.itertuples(index=False, name=None)
    ]

    cursor.executemany(query, values)

    connection.commit()

    print(
        f"Imported {min(start + batch_size, len(df))} "
        f"/ {len(df)} records"
    )


# STEP 7: Verify imported records

cursor.execute("""
SELECT COUNT(*)
FROM cosmetics_products_fixed
""")

total_records = cursor.fetchone()[0]

print("\n========== IMPORT SUMMARY ==========")
print("CSV records:", len(df))
print("MySQL records:", total_records)

if total_records == len(df):
    print("SUCCESS: All records imported correctly!")
else:
    print("WARNING: Record count mismatch!")


# STEP 8: Close connection

cursor.close()
connection.close()

print("MySQL connection closed.")
