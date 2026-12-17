'''Create a Pandas DataFrame of at least 15 sales transactions ( Order_ID, Date, Region, Category, Product, 
Units_Sold, Unit_Price ) containing intentional missing values ( NaN ) and 2 duplicate rows. Remove 
duplicates, impute missing values using column median/mode, compute Total_Sales via Series arithmetic
& data alignment, filter using loc / iloc , and produce grouped summaries ( groupby + agg : sum, mean, 
count) by Region and Category along with describe() '''


import pandas as pd
import numpy as np

# 1. Create sales transaction data

data = {
    "Order_ID": [
        101, 102, 103, 104, 105, 106,
        107, 108, 109, 110, 111, 112,
        113, 114, 115, 116, 117, 118
    ],

    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15",
        "2026-12-16", "2026-12-17", "2026-12-18"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", np.nan, "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North"
    ],

    "Category": [
        "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", np.nan,
        "Electronics", "Furniture", "Clothing",
        "Electronics", "Furniture", "Clothing"
    ],

    "Product": [
        "Laptop", "Shirt", "Chair", "Mobile",
        "Jeans", "Table", "Headphones", "Jacket",
        "Sofa", "Tablet", "Shoes", "Desk",
        "Camera", "Bed", "T-shirt", "Monitor",
        "Cupboard", "Shorts"
    ],

    "Units_Sold": [
        2, 5, 3, np.nan, 4, 2, 6, 3, 1,
        2, 5, 3, 4, np.nan, 6, 2, 1, 4
    ],

    "Unit_Price": [
        50000, 1200, 8000, 30000, np.nan,
        15000, 2500, 3500, 40000, 20000,
        1800, 10000, np.nan, 45000, 900,
        12000, 22000, 1500
    ]
}

df = pd.DataFrame(data)

# Add 2 intentional duplicate rows
df = pd.concat(
    [df, df.iloc[[0, 1]]],
    ignore_index=True
)

print("1. ORIGINAL DATAFRAME:")
print(df)

print("\nOriginal Shape:", df.shape)


# 2. Remove duplicate rows

df = df.drop_duplicates()

print("\n2. DATA AFTER REMOVING DUPLICATES:")
print(df)

print("Shape after removing duplicates:", df.shape)


# 3. Handle missing values

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Fill numerical missing values using median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill categorical missing values using mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

print("\n3. DATA AFTER HANDLING MISSING VALUES:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())


# 4. Calculate Total Sales using Series arithmetic

# Create separate Series
units = df["Units_Sold"]
price = df["Unit_Price"]

# Multiply aligned Series by their index
df["Total_Sales"] = units * price

print("\n4. TOTAL SALES:")
print(df[["Order_ID", "Units_Sold",
          "Unit_Price", "Total_Sales"]])


# Demonstrate data alignment
print("\nSERIES DATA ALIGNMENT:")

series_a = pd.Series([100, 200, 300], index=["A", "B", "C"])
series_b = pd.Series([10, 20, 30], index=["B", "C", "D"])

print("Series A:")
print(series_a)

print("Series B:")
print(series_b)

print("Addition after index alignment:")
print(series_a + series_b)


# 5. Filtering using loc and iloc

print("\n5. FILTERING USING loc:")

# Select North region transactions
north_sales = df.loc[df["Region"] == "North"]

print(north_sales)

# Select transactions with Total Sales above 20000
high_sales = df.loc[df["Total_Sales"] > 20000]

print("\nSales Above 20000:")
print(high_sales)


print("\nFILTERING USING iloc:")

# First five rows
print(df.iloc[0:5])

# First three rows and first four columns
print(df.iloc[0:3, 0:4])


# 6. Grouping by Region

print("\n6. REGION-WISE SALES SUMMARY:")

region_summary = df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Units=("Units_Sold", "mean"),
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(region_summary)


# 7. Grouping by Category

print("\n7. CATEGORY-WISE SALES SUMMARY:")

category_summary = df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Units=("Units_Sold", "mean"),
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(category_summary)


# 8. Statistical description

print("\n8. DESCRIPTIVE STATISTICS:")

print(df.describe())

# 9. Final summary

print("\n9. FINAL SALES SUMMARY:")

print("Total Transactions:", len(df))
print("Total Units Sold:", df["Units_Sold"].sum())
print("Total Revenue:", df["Total_Sales"].sum())
print("Highest Sale:", df["Total_Sales"].max())
print("Lowest Sale:", df["Total_Sales"].min())

print("\nSales Data Analysis Completed Successfully!")
