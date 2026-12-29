
import pandas as pd
from pathlib import Path

# 1. Define project paths
project_path = Path(
    r"C:\Users\DELL\OneDrive\Desktop\Beauty_Product_Pricing_Analytics"
)

raw_file = project_path / "data" / "raw" / "ecommerce_cosmetics.csv"
cleaned_folder = project_path / "data" / "cleaned"

cleaned_folder.mkdir(parents=True, exist_ok=True)

# 2. Load original dataset
df = pd.read_csv(raw_file, encoding="cp1252")

print("Original dataset shape:", df.shape)

# 3. Create a working copy
cleaned_df = df.copy()

# 4. Remove unnecessary spaces from text columns
text_columns = cleaned_df.select_dtypes(
    include=["object", "string"]
).columns

for column in text_columns:
    cleaned_df[column] = cleaned_df[column].str.strip()

# 5. Standardize website names
cleaned_df["website"] = (
    cleaned_df["website"].str.lower().str.strip().str.title()
)

# 6. Preserve original rating values for auditing
cleaned_df["rating_original"] = cleaned_df["rating"]

# Convert ratings into numeric values
cleaned_df["rating"] = pd.to_numeric(
    cleaned_df["rating"], errors="coerce"
)

# Ratings outside the expected 0–5 range are invalid
invalid_rating_mask = ~cleaned_df["rating"].between(0, 5)

print("\nInvalid ratings identified:", invalid_rating_mask.sum())

cleaned_df.loc[invalid_rating_mask, "rating"] = float("nan")

# 7. Convert price into numeric format
cleaned_df["price"] = pd.to_numeric(
    cleaned_df["price"], errors="coerce"
)

# 8. Convert review counts into numeric format
cleaned_df["noofratings"] = pd.to_numeric(
    cleaned_df["noofratings"]
    .astype("string")
    .str.replace(",", "", regex=False),
    errors="coerce"
)

# 9. Check and remove exact duplicate records
print("\nDuplicate records before removal:",
      cleaned_df.duplicated().sum())

cleaned_df = cleaned_df.drop_duplicates()

print("Duplicate records after removal:",
      cleaned_df.duplicated().sum())

# 10. Save cleaned dataset
output_file = cleaned_folder / "cosmetics_cleaned.csv"

cleaned_df.to_csv(output_file, index=False)

# 11. Display cleaning summary
print("\n========== CLEANING SUMMARY ==========")

print("Original shape:", df.shape)
print("Cleaned shape:", cleaned_df.shape)

print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())

print("\nWebsite distribution:")
print(cleaned_df["website"].value_counts())

print("\nRating summary:")
print(cleaned_df["rating"].describe())

print("\nCleaned dataset saved at:")
print(output_file)


print("\n========== RATING VALIDATION ==========")

raw_rating = pd.to_numeric(df["rating"], errors="coerce")

original_missing_ratings = df["rating"].isna().sum()

invalid_nonmissing_ratings = (
    df["rating"].notna() &
    ~raw_rating.between(0, 5)
)

print("Originally missing ratings:", original_missing_ratings)
print("Non-numeric or out-of-range ratings:",
      invalid_nonmissing_ratings.sum())

print("\nSuspicious original rating values:")
print(df.loc[
    invalid_nonmissing_ratings,
    "rating"
].value_counts().head(30))


print("\n========== REVIEW COUNT VALIDATION ==========")

raw_reviews = (
    df["noofratings"]
    .astype("string")
    .str.strip()
    .str.replace(",", "", regex=False)
)

numeric_reviews = pd.to_numeric(raw_reviews, errors="coerce")

failed_review_conversion = (
    df["noofratings"].notna() &
    numeric_reviews.isna()
)

print("Originally missing review counts:",
      df["noofratings"].isna().sum())

print("Review counts that failed conversion:",
      failed_review_conversion.sum())

print("\nUnconverted review count values:")
print(
    df.loc[failed_review_conversion, "noofratings"]
    .value_counts()
    .head(30)
)

print("\nSample affected products:")
print(
    df.loc[
        failed_review_conversion,
        ["product_name", "website", "noofratings"]
    ].head(20).to_string(index=False)
)


# Preserve original rating values
cleaned_df["rating_original"] = cleaned_df["rating"]

# Extract ratings written as "2.8 out of 5 stars"
rating_text = cleaned_df["rating"].astype("string").str.strip()

extracted_ratings = rating_text.str.extract(
    r"^(\d+(?:\.\d+)?)\s*out of 5 stars$",
    flags=0,
    expand=False
)

# Convert ordinary numeric ratings and extracted text ratings
cleaned_df["rating"] = pd.to_numeric(
    rating_text.str.replace(",", "", regex=False),
    errors="coerce"
)

cleaned_df["rating"] = cleaned_df["rating"].fillna(
    pd.to_numeric(extracted_ratings, errors="coerce")
)

# Only ratings between 0 and 5 are valid
invalid_ratings = (
    cleaned_df["rating"].notna() &
    ~cleaned_df["rating"].between(0, 5)
)

print("Invalid non-missing ratings:", invalid_ratings.sum())

cleaned_df.loc[invalid_ratings, "rating"] = float("nan")



# Preserve original review count values
cleaned_df["noofratings_original"] = cleaned_df["noofratings"]

# Extract numbers from values such as:
# "2 ratings", "1,617 ratings", or "1617"

review_text = cleaned_df["noofratings"].astype("string").str.strip()

extracted_reviews = review_text.str.extract(
    r"^([\d,]+)\s*(?:ratings?)?$",
    expand=False
)

cleaned_df["noofratings"] = pd.to_numeric(
    extracted_reviews.str.replace(",", "", regex=False),
    errors="coerce"
)

print(
    "Review counts successfully recovered:",
    cleaned_df["noofratings"].notna().sum()
)


print("\n========== FINAL DATA QUALITY CHECK ==========")

print("Dataset shape:", cleaned_df.shape)

print("\nRating statistics:")
print(cleaned_df["rating"].describe())

print("\nRating values outside 0–5:",
      (~cleaned_df["rating"].dropna().between(0, 5)).sum())

print("\nMissing ratings:", cleaned_df["rating"].isna().sum())

print("\nMissing review counts:",
      cleaned_df["noofratings"].isna().sum())

print("\nReview count examples:")
print(
    cleaned_df[
        ["noofratings_original", "noofratings"]
    ].dropna().head(15).to_string(index=False)
)

print("\nRating recovery examples:")
print(
    cleaned_df[
        ["rating_original", "rating"]
    ].dropna().head(15).to_string(index=False)
)


print("\n========== TEXT COLUMN INVESTIGATION ==========")

columns_to_check = [
    "country",
    "category",
    "subcategory",
    "brand",
    "form",
    "type",
    "color"
]

for column in columns_to_check:
    print(f"\n--- {column.upper()} ---")

    print("Unique values:", cleaned_df[column].nunique())

    print(
        cleaned_df[column]
        .value_counts(dropna=False)
        .head(20)
        .to_string()
    )


print("\n========== CATEGORY SPELLING CHECK ==========")

for column in ["category", "subcategory", "brand"]:
    normalized = (
        cleaned_df[column]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    print(f"\n{column}:")
    print("Original unique values:", cleaned_df[column].nunique())
    print("After basic normalization:", normalized.nunique())


print("\n========== BRAND NAME VARIATIONS ==========")

brand_normalized = (
    cleaned_df["brand"]
    .astype("string")
    .str.strip()
    .str.lower()
)

brand_variations = pd.DataFrame({
    "original": cleaned_df["brand"],
    "normalized": brand_normalized
})

brand_groups = (
    brand_variations.groupby("normalized")["original"]
    .agg(lambda x: sorted(x.unique().tolist()))
)

brand_groups = brand_groups[
    brand_groups.apply(len) > 1
]

print("Brand groups with spelling variations:", len(brand_groups))
print(brand_groups.head(40).to_string())


print("\n========== COLOR VARIATIONS ==========")

color_normalized = (
    cleaned_df["color"]
    .astype("string")
    .str.strip()
    .str.lower()
)

color_variations = pd.DataFrame({
    "original": cleaned_df["color"],
    "normalized": color_normalized
})

color_groups = (
    color_variations.groupby("normalized")["original"]
    .agg(lambda x: sorted(x.unique().tolist()))
)

color_groups = color_groups[
    color_groups.apply(len) > 1
]

print(color_groups.head(40).to_string())


print("\n========== UNUSUAL FORM VALUES ==========")

print(
    cleaned_df["form"]
    .value_counts()
    .tail(15)
    .to_string()
)


print("\n========== TYPE VARIATIONS ==========")

print(
    cleaned_df["type"]
    .value_counts(dropna=False)
    .tail(30)
    .to_string()
)


# 5. Standardize brand names

brand_key = (
    cleaned_df["brand"]
    .astype("string")
    .str.strip()
    .str.casefold()
)

brand_display_names = (
    pd.DataFrame({
        "brand_key": brand_key,
        "brand_original": cleaned_df["brand"]
    })
    .groupby("brand_key")["brand_original"]
    .agg(lambda values: values.value_counts().index[0])
    .to_dict()
)

cleaned_df["brand"] = brand_key.map(brand_display_names)

print("\nBrand standardization completed.")
print("Unique brands after standardization:",
      cleaned_df["brand"].nunique())


# 6. Standardize color values

color_key = (
    cleaned_df["color"]
    .astype("string")
    .str.strip()
    .str.casefold()
)

# Use the most frequent original spelling for capitalization variations
color_display_names = (
    pd.DataFrame({
        "color_key": color_key,
        "color_original": cleaned_df["color"]
    })
    .dropna()
    .groupby("color_key")["color_original"]
    .agg(lambda values: values.value_counts().index[0])
    .to_dict()
)

cleaned_df["color"] = color_key.map(color_display_names)

# Correct clear spelling variations
color_corrections = {
    "no colour": "No color",
    "no": "No color",
    "multi color": "Multicolor",
    "multi-color": "Multicolor",
    "multicolour": "Multicolor",
    "as per image": "As shown in picture",
    "as shown picture": "As shown in picture"
}

cleaned_df["color"] = (
    cleaned_df["color"]
    .astype("string")
    .str.strip()
    .str.casefold()
    .replace(color_corrections)
    .fillna(pd.NA)
)

# Display results
print("\nColor standardization completed.")
print("Unique colors after standardization:",
      cleaned_df["color"].nunique())


print("\n========== CLEANING STAGE SUMMARY ==========")

print("Final dataset shape:", cleaned_df.shape)

print("\nMissing values:")
print(cleaned_df.isnull().sum())

print("\nDuplicate records:", cleaned_df.duplicated().sum())

print("\nUnique brands:", cleaned_df["brand"].nunique())
print("Unique colors:", cleaned_df["color"].nunique())
print("Unique categories:", cleaned_df["category"].nunique())
print("Unique subcategories:", cleaned_df["subcategory"].nunique())

print("\nSaved file:", output_file)

print("\n========== FINAL DATASET VERIFICATION ==========")

print("Final dataset shape:", cleaned_df.shape)

print("\nColumn data types:")
print(cleaned_df.dtypes)

print("\nRating range:")
print(cleaned_df["rating"].min(), "to", cleaned_df["rating"].max())

print("\nPrice range:")
print(cleaned_df["price"].min(), "to", cleaned_df["price"].max())

print("\nReview count range:")
print(cleaned_df["noofratings"].min(), "to", cleaned_df["noofratings"].max())

print("\nCleaned file saved at:")
print(output_file)

import pandas as pd

file_path = r"C:\Users\DELL\OneDrive\Desktop\Beauty_Product_Pricing_Analytics\data\cleaned\cosmetics_cleaned.csv"

df = pd.read_csv(file_path)

print("Dataset shape:", df.shape)
print("Columns:", df.columns.tolist())