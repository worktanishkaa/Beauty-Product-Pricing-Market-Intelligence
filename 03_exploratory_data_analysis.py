
import pandas as pd
from pathlib import Path

# Load cleaned dataset
file_path = Path(
    r"C:\Users\DELL\OneDrive\Desktop\Beauty_Product_Pricing_Analytics\data\cleaned\cosmetics_cleaned.csv"
)

df = pd.read_csv(file_path)

# Step 1: Numerical analysis
print("\n========== NUMERICAL DATA ANALYSIS ==========")

numerical_columns = ["price", "rating", "noofratings"]

print("\nStatistical Summary:")
print(df[numerical_columns].describe())

print("\nMedian Values:")
print(df[numerical_columns].median())

print("\nSkewness:")
print(df[numerical_columns].skew())

print("\n========== END OF STEP 1 ==========")


import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Step 2: Distribution analysis

sns.set_theme(style="whitegrid")

# Create transformed values for visualization
df["log_price"] = np.log1p(df["price"])
df["log_reviews"] = np.log1p(df["noofratings"])

# Create three histograms
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Price distribution
sns.histplot(
    data=df,
    x="log_price",
    bins=40,
    kde=True,
    ax=axes[0]
)
axes[0].set_title("Distribution of Product Prices")
axes[0].set_xlabel("Log-transformed Price")

# Rating distribution
sns.histplot(
    data=df,
    x="rating",
    bins=20,
    kde=True,
    ax=axes[1]
)
axes[1].set_title("Distribution of Product Ratings")
axes[1].set_xlabel("Rating")

# Review count distribution
sns.histplot(
    data=df,
    x="log_reviews",
    bins=40,
    kde=True,
    ax=axes[2]
)
axes[2].set_title("Distribution of Review Counts")
axes[2].set_xlabel("Log-transformed Review Count")

plt.tight_layout()
plt.savefig(
    "reports/numerical_distributions.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()



# Step 3: Outlier analysis using boxplots

fig, axes = plt.subplots(1, 3, figsize=(17, 5))

# Price boxplot
sns.boxplot(
    y=df["price"].dropna(),
    ax=axes[0]
)
axes[0].set_title("Price Outlier Analysis")
axes[0].set_ylabel("Product Price")

# Rating boxplot
sns.boxplot(
    y=df["rating"].dropna(),
    ax=axes[1]
)
axes[1].set_title("Rating Outlier Analysis")
axes[1].set_ylabel("Product Rating")

# Review count boxplot
sns.boxplot(
    y=df["noofratings"].dropna(),
    ax=axes[2]
)
axes[2].set_title("Review Count Outlier Analysis")
axes[2].set_ylabel("Number of Reviews")

plt.tight_layout()

plt.savefig(
    "reports/numerical_outlier_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Step 4: Calculate outliers using IQR

print("\n========== IQR OUTLIER ANALYSIS ==========")

numerical_columns = ["price", "rating", "noofratings"]

for column in numerical_columns:

    data = df[column].dropna()

    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - (1.5 * IQR)
    upper_limit = Q3 + (1.5 * IQR)

    lower_outliers = data[data < lower_limit]
    upper_outliers = data[data > upper_limit]

    total_outliers = len(lower_outliers) + len(upper_outliers)

    print(f"\nColumn: {column}")
    print("Q1:", Q1)
    print("Q3:", Q3)
    print("IQR:", IQR)
    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)
    print("Lower outliers:", len(lower_outliers))
    print("Upper outliers:", len(upper_outliers))
    print("Total outliers:", total_outliers)
    print("Outlier percentage:", round(
        (total_outliers / len(data)) * 100, 2
    ), "%")

print("\n========== END OF OUTLIER ANALYSIS ==========")


# Step 5: Investigating high-priced products

print("\n========== PRICE OUTLIER INVESTIGATION ==========")

price_outliers = df[df["price"] > 6400.25].copy()

print("\nTotal high-priced products:", len(price_outliers))

print("\nTop 20 most expensive products:")

columns_to_display = [
    "product_name",
    "brand",
    "category",
    "subcategory",
    "website",
    "country",
    "price"
]

print(
    price_outliers[columns_to_display]
    .sort_values(by="price", ascending=False)
    .head(20)
    .to_string(index=False)
)

print("\nHigh-priced products by website:")
print(price_outliers["website"].value_counts())

print("\nHigh-priced products by category:")
print(price_outliers["category"].value_counts())

print("\n========== END OF PRICE INVESTIGATION ==========")


# Step 6: Price Outlier Analysis by Country and Website

print("\n========== PRICE OUTLIERS BY COUNTRY ==========")

country_analysis = price_outliers.groupby("country")["price"].agg(
    ["count", "min", "median", "mean", "max"]
)

print(country_analysis.round(2))


print("\n========== PRICE OUTLIERS BY WEBSITE ==========")

website_analysis = price_outliers.groupby("website")["price"].agg(
    ["count", "min", "median", "mean", "max"]
)

print(website_analysis.round(2))


print("\n========== COUNTRY-WEBSITE BREAKDOWN ==========")

country_website_analysis = price_outliers.groupby(
    ["country", "website"]
).agg(
    product_count=("price", "count"),
    median_price=("price", "median"),
    maximum_price=("price", "max")
)

print(country_website_analysis.round(2))

print("\n========== END OF ANALYSIS ==========")


# Step 7: High-priced products by brand

print("\n========== HIGH-PRICED PRODUCTS BY BRAND ==========")

brand_analysis = (
    price_outliers.groupby("brand")
    .agg(
        product_count=("price", "count"),
        median_price=("price", "median"),
        maximum_price=("price", "max")
    )
    .sort_values("product_count", ascending=False)
)

print("\nTop 20 brands by number of high-priced products:")
print(brand_analysis.head(20).round(2))

print("\nTop 20 brands by maximum recorded price:")
print(
    brand_analysis.sort_values(
        "maximum_price", ascending=False
    ).head(20).round(2)
)

print("\n========== END OF BRAND ANALYSIS ==========")

from pathlib import Path

PROJECT_DIR = Path(
    r"C:\Users\DELL\OneDrive\Desktop\Beauty_Product_Pricing_Analytics"
)

REPORTS_DIR = PROJECT_DIR / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

plt.savefig(
    "reports/numerical_distributions.png",
    dpi=300,
    bbox_inches="tight"
)
plt.savefig(
    "reports/numerical_outlier_analysis.png",
    dpi=300,
    bbox_inches="tight"
)


# Step 8: Extreme Price Investigation

print("\n========== EXTREME PRICE INVESTIGATION ==========")

extreme_prices = df[df["price"] > 30000].copy()

print("\nTotal records above 30000:", len(extreme_prices))

extreme_columns = [
    "product_name",
    "brand",
    "category",
    "subcategory",
    "website",
    "country",
    "size",
    "price"
]

print("\nExtreme-priced product details:")

print(
    extreme_prices[extreme_columns]
    .sort_values("price", ascending=False)
    .to_string(index=False)
)

print("\nExtreme-priced products by website:")
print(extreme_prices["website"].value_counts())

print("\nExtreme-priced products by brand:")
print(extreme_prices["brand"].value_counts().head(15))

print("\n========== END OF EXTREME PRICE INVESTIGATION ==========")


# Step 9: Compare Extreme Prices Within Subcategories

print("\n========== SUBCATEGORY PRICE COMPARISON ==========")

# Calculate price statistics for each subcategory
subcategory_stats = (
    df.groupby("subcategory")["price"]
    .agg(
        product_count="count",
        median_price="median",
        average_price="mean",
        maximum_price="max"
    )
    .round(2)
)

# Display statistics for subcategories containing extreme-priced products
extreme_subcategories = extreme_prices["subcategory"].dropna().unique()

print("\nSubcategory price statistics:")

print(
    subcategory_stats
    .loc[subcategory_stats.index.isin(extreme_subcategories)]
    .sort_values("median_price", ascending=False)
    .to_string()
)

# Compare each extreme product against its subcategory median
extreme_comparison = extreme_prices[
    ["product_name", "brand", "subcategory", "price"]
].copy()

extreme_comparison["subcategory_median"] = (
    extreme_comparison["subcategory"]
    .map(subcategory_stats["median_price"])
)

extreme_comparison["price_to_median_ratio"] = (
    extreme_comparison["price"] /
    extreme_comparison["subcategory_median"]
).round(2)

print("\nExtreme products compared with their subcategory median:")

print(
    extreme_comparison
    .sort_values("price_to_median_ratio", ascending=False)
    .to_string(index=False)
)

print("\n========== END OF SUBCATEGORY COMPARISON ==========")


# Step 10: Visualize Subcategory Median Prices

subcategory_plot = (
    df.groupby("subcategory")["price"]
    .median()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=subcategory_plot.values,
    y=subcategory_plot.index
)

plt.title("Top 10 Subcategories by Median Product Price")
plt.xlabel("Median Price")
plt.ylabel("Product Subcategory")
plt.tight_layout()

plt.savefig(
    REPORTS_DIR / "subcategory_median_price.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# Step 11: Category-wise Price Comparison

print("\n========== CATEGORY-WISE PRICE COMPARISON ==========")

category_price = (
    df.groupby("category")["price"]
    .agg(
        product_count="count",
        median_price="median",
        average_price="mean",
        maximum_price="max"
    )
    .sort_values("median_price", ascending=False)
)

print("\nCategory price statistics:")
print(category_price.round(2))

print("\n========== END OF CATEGORY PRICE COMPARISON ==========")


# Step 13: Category-wise Product Distribution

print("\n========== CATEGORY-WISE PRODUCT DISTRIBUTION ==========")

category_count = df["category"].value_counts()

print("\nProduct count by category:")
print(category_count)

print("\nProduct percentage by category:")
print((category_count / len(df) * 100).round(2))

plt.figure(figsize=(10, 6))

sns.barplot(
    x=category_count.index,
    y=category_count.values
)

plt.title("Beauty Product Distribution by Category")
plt.xlabel("Category")
plt.ylabel("Number of Products")
plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    REPORTS_DIR / "category_product_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n========== END OF CATEGORY DISTRIBUTION ==========")


# Step 14: Top 15 Brands by Product Count

print("\n========== TOP BEAUTY BRANDS ==========")

brand_count = df["brand"].value_counts().head(15)

print("\nTop 15 brands by product count:")
print(brand_count)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=brand_count.values,
    y=brand_count.index
)

plt.title("Top 15 Beauty Brands by Product Count")
plt.xlabel("Number of Products")
plt.ylabel("Brand")

plt.tight_layout()

plt.savefig(
    REPORTS_DIR / "top_15_brands.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n========== END OF BRAND ANALYSIS ==========")


# Step 15: Brand-wise Pricing Analysis

print("\n========== BRAND-WISE PRICING ANALYSIS ==========")

top_brands = df["brand"].value_counts().head(10).index

brand_price = (
    df[df["brand"].isin(top_brands)]
    .groupby("brand")["price"]
    .agg(
        product_count="count",
        median_price="median",
        average_price="mean",
        maximum_price="max"
    )
    .sort_values("median_price", ascending=False)
)

print("\nTop 10 brands pricing statistics:")
print(brand_price.round(2))

print("\n========== END OF BRAND PRICING ANALYSIS ==========")


# Step 15: Brand-wise Pricing Analysis

print("\n========== BRAND-WISE PRICING ANALYSIS ==========")

top_brands = df["brand"].value_counts().head(10).index

brand_price = (
    df[df["brand"].isin(top_brands)]
    .groupby("brand")["price"]
    .agg(
        product_count="count",
        median_price="median",
        average_price="mean",
        maximum_price="max"
    )
    .sort_values("median_price", ascending=False)
)

print("\nTop 10 brands pricing statistics:")
print(brand_price.round(2))

print("\n========== END OF BRAND PRICING ANALYSIS ==========")


# Step 17: Customer Review Analysis

print("\n========== CUSTOMER REVIEW ANALYSIS ==========")

print("\nReview count statistics:")
print(df["noofratings"].describe().round(2))

print("\nTop 15 products by number of reviews:")

top_reviewed = (
    df[["product_name", "brand", "category", "rating", "noofratings"]]
    .dropna(subset=["noofratings"])
    .sort_values("noofratings", ascending=False)
    .head(15)
)

print(top_reviewed.to_string(index=False))

# Review count distribution
plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="noofratings",
    bins=50
)

plt.title("Distribution of Customer Review Counts")
plt.xlabel("Number of Reviews")
plt.ylabel("Number of Products")

plt.tight_layout()

plt.savefig(
    REPORTS_DIR / "review_count_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n========== END OF REVIEW ANALYSIS ==========")


# Step 17: Customer Review Analysis

print("\n========== CUSTOMER REVIEW ANALYSIS ==========")

print("\nReview count statistics:")
print(df["noofratings"].describe().round(2))

print("\nTop 15 products by number of reviews:")

top_reviewed = (
    df[["product_name", "brand", "category", "rating", "noofratings"]]
    .dropna(subset=["noofratings"])
    .sort_values("noofratings", ascending=False)
    .head(15)
)

print(top_reviewed.to_string(index=False))

# Review count distribution
plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="noofratings",
    bins=50
)

plt.title("Distribution of Customer Review Counts")
plt.xlabel("Number of Reviews")
plt.ylabel("Number of Products")

plt.tight_layout()

plt.savefig(
    REPORTS_DIR / "review_count_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n========== END OF REVIEW ANALYSIS ==========")


# Step 18: Price vs Rating Analysis

print("\n========== PRICE VS RATING ANALYSIS ==========")

price_rating = df[["price", "rating"]].dropna()

# Correlation analysis
correlation = price_rating["price"].corr(price_rating["rating"])

print("\nCorrelation between price and rating:")
print(round(correlation, 3))

# Average rating by price range
price_rating["price_range"] = pd.cut(
    price_rating["price"],
    bins=[0, 500, 1000, 2500, 5000, float("inf")],
    labels=["Budget", "Affordable", "Mid-Range", "Premium", "Luxury"]
)

rating_by_price = (
    price_rating.groupby("price_range", observed=False)["rating"]
    .agg(["count", "mean", "median"])
)

print("\nRating statistics by price range:")
print(rating_by_price.round(2))

# Scatter plot
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=price_rating,
    x="price",
    y="rating",
    alpha=0.4
)

plt.title("Relationship Between Product Price and Customer Rating")
plt.xlabel("Product Price")
plt.ylabel("Customer Rating")

plt.tight_layout()

plt.savefig(
    REPORTS_DIR / "price_vs_rating.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n========== END OF PRICE VS RATING ANALYSIS ==========")


# Step 19: Missing Value Analysis

print("\n========== MISSING VALUE ANALYSIS ==========")

missing_count = df.isnull().sum()

missing_percentage = (
    df.isnull().sum() / len(df) * 100
)

missing_summary = pd.DataFrame({
    "Missing Values": missing_count,
    "Missing Percentage": missing_percentage.round(2)
})

missing_summary = missing_summary.sort_values(
    "Missing Percentage",
    ascending=False
)

print("\nMissing value summary:")
print(missing_summary)


missing_plot = missing_summary[
    missing_summary["Missing Values"] > 0
]

plt.figure(figsize=(12, 6))

sns.barplot(
    x=missing_plot.index,
    y=missing_plot["Missing Percentage"]
)

plt.title("Missing Values by Column")
plt.xlabel("Dataset Columns")
plt.ylabel("Missing Values (%)")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig(
    REPORTS_DIR / "missing_value_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\n========== END OF MISSING VALUE ANALYSIS ==========")

