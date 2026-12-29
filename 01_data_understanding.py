
import pandas as pd
from pathlib import Path

file_path = Path(
    r"C:\Users\DELL\OneDrive\Desktop\Beauty_Product_Pricing_Analytics\data\raw\ecommerce_cosmetics.csv"
)

print("File exists:", file_path.exists())
print("Is actual file:", file_path.is_file())

if file_path.is_file():
    df = pd.read_csv(file_path, encoding="cp1252")
    print("\nDATASET LOADED SUCCESSFULLY")
    print("Shape:", df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isna().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

else:
    print("\nCSV file not found. Please check the file location.")


# Further Dataset Exploration

print("\n========== DATASET OVERVIEW ==========")

print("\nTotal Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\n========== UNIQUE VALUES ==========")

print("\nWebsites:")
print(df["website"].value_counts())

print("\nCountries:")
print(df["country"].value_counts())

print("\nProduct Categories:")
print(df["category"].value_counts())

print("\nTop 10 Brands:")
print(df["brand"].value_counts().head(10))

print("\n========== MISSING VALUE PERCENTAGE ==========")

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage.sort_values(ascending=False).round(2))

print("\n========== NUMERIC PRICE SUMMARY ==========")

print(df["price"].describe())


print("\n========== WEBSITE CLEANING CHECK ==========")

print("Original website names:")
print(df["website"].unique())

print("\n========== COUNTRY-WISE PRICE ==========")

print(df.groupby("country")["price"].agg(
    ["count", "mean", "median", "min", "max"]
).round(2))

print("\n========== RATING INVESTIGATION ==========")

print("Sample rating values:")
print(df["rating"].dropna().unique()[:30])

print("\n========== NUMBER OF RATINGS ==========")

print(df["noofratings"].dropna().head(20).tolist())

print("\n========== PRODUCT SIZE INVESTIGATION ==========")

print(df["size"].dropna().unique()[:30])

print("\n========== DUPLICATE INVESTIGATION ==========")

duplicates = df[df.duplicated(keep=False)]

print("Total rows involved in duplicates:", len(duplicates))

print("\nSample duplicate records:")
print(duplicates.head(10).to_string(index=False))

print("\n========== SUBCATEGORY DISTRIBUTION ==========")

print(df["subcategory"].value_counts().head(15))


print("\n========== INVALID RATING INVESTIGATION ==========")

# Convert rating column into numeric values for investigation
rating_numeric = pd.to_numeric(
    df["rating"], errors="coerce"
)

# Find ratings outside the 0–5 range
invalid_ratings = df[
    rating_numeric.notna() &
    (~rating_numeric.between(0, 5))
]

print("Total invalid ratings:", len(invalid_ratings))

print("\nInvalid rating records:")

print(
    invalid_ratings[
        ["product_name", "website", "country",
         "price", "rating", "noofratings"]
    ].head(30).to_string(index=False)
)

print("\n========== RATING SUMMARY ==========")

print(rating_numeric.describe())

print("\n========== WEBSITE STANDARDIZATION CHECK ==========")

print("Before standardization:")
print(df["website"].value_counts())

print("\nAfter standardization:")
print(df["website"].str.strip().str.title().value_counts())


print("\n========== SUSPICIOUS RATING ANALYSIS ==========")

rating_numeric = pd.to_numeric(
    df["rating"], errors="coerce"
)

# Identify ratings greater than 5
suspicious = df[rating_numeric > 5].copy()

print("\nSuspicious records by website:")
print(suspicious["website"].value_counts())

print("\nSuspicious records by website and missing rating count:")

print(
    suspicious.groupby("website")["noofratings"]
    .apply(lambda x: x.isna().sum())
)

print("\nSuspicious rating values:")
print(suspicious["rating"].value_counts().sort_index())

print("\nFirst 20 suspicious records:")
print(
    suspicious[
        ["product_name", "website", "country",
         "rating", "noofratings"]
    ].head(20).to_string(index=False)
)

print("\n========== RATING COUNT CHECK ==========")

print("Missing noofratings among suspicious records:",
      suspicious["noofratings"].isna().sum())

print("Total suspicious records:",
      len(suspicious))

#FLIPKART

print("\n========== FLIPKART RATING MAPPING CHECK ==========")

flipkart_suspicious = df[
    (df["website"].str.lower() == "flipkart") &
    (pd.to_numeric(df["rating"], errors="coerce") > 5)
].copy()

print("Total records:", len(flipkart_suspicious))

print(
    flipkart_suspicious[
        ["product_name", "rating", "noofratings"]
    ].to_string(index=False)
)

print("\n========== FLIPKART VALID RATING SAMPLE ==========")

flipkart_valid = df[
    (df["website"].str.lower() == "flipkart") &
    (pd.to_numeric(df["rating"], errors="coerce").between(0, 5))
]

print(
    flipkart_valid[
        ["product_name", "rating", "noofratings"]
    ].head(15).to_string(index=False)
)


print("\n========== PRICE INVESTIGATION ==========")

print("Price values below zero:")
print(df[df["price"] < 0][["product_name", "price"]])

print("\nPrice values equal to zero:")
print(df[df["price"] == 0][["product_name", "price"]])

print("\nHighest 15 prices:")
print(
    df[["product_name", "country", "website", "price"]]
    .sort_values("price", ascending=False)
    .head(15)
    .to_string(index=False)
)

print("\n========== REVIEW COUNT INVESTIGATION ==========")

review_counts = pd.to_numeric(
    df["noofratings"].str.replace(",", "", regex=False),
    errors="coerce"
)

print("Negative review counts:", (review_counts < 0).sum())

print("\nHighest 15 review counts:")
print(review_counts.sort_values(ascending=False).head(15))

print("\n========== HIGHEST REVIEW COUNT RECORDS ==========")

df["review_count_numeric"] = pd.to_numeric(
    df["noofratings"].str.replace(",", "", regex=False),
    errors="coerce"
)

print(
    df.sort_values(
        "review_count_numeric",
        ascending=False
    )[
        ["product_name", "website", "country", "rating", "noofratings"]
    ].head(20).to_string(index=False)
)


print("\n========== PRICE DISTRIBUTION BY WEBSITE ==========")

print(
    df.groupby(["country", "website"])["price"]
    .agg(["count", "min", "median", "mean", "max"])
    .round(2)
)


print("\n========== PRICE OUTLIER INVESTIGATION ==========")

Q1 = df["price"].quantile(0.25)
Q3 = df["price"].quantile(0.75)

IQR = Q3 - Q1

upper_limit = Q3 + (1.5 * IQR)

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Upper outlier limit:", upper_limit)

price_outliers = df[df["price"] > upper_limit]

print("Total potential price outliers:", len(price_outliers))

print(
    price_outliers[
        ["product_name", "website", "country", "price"]
    ].sort_values("price", ascending=False)
    .head(25).to_string(index=False)
)