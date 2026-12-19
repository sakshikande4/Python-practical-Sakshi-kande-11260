import pandas as pd
import numpy as np

# Create sales dataset
data = {
    "Order_ID": range(101, 116),
    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15"
    ],
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food"
    ],
    "Product": [
        "Laptop", "Shirt", "Rice", "Phone", "Jeans",
        "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
        "Shirt", "Rice", "Phone", "Jeans", "Sugar"
    ],
    "Units_Sold": [
        2, 5, 10, 3, np.nan, 8, 4, 6, 12,
        2, 7, 9, 3, 5, 10
    ],
    "Unit_Price": [
        50000, 800, 50, 20000, 1200, np.nan,
        30000, 1500, 45, 50000, 800, 50,
        20000, 1200, 45
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate total sales using Series arithmetic
df["Total_Sales"] = (
    df["Units_Sold"] * df["Unit_Price"]
)

# Demonstrate Series alignment
units = df["Units_Sold"]
prices = df["Unit_Price"]

sales = units.mul(prices)
df["Total_Sales"] = sales

# Using loc
print("\nUsing loc:")
print(df.loc[df["Region"] == "North"])

# Using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

# Group by Region
print("\nRegion-wise Summary:")
print(
    df.groupby("Region")["Total_Sales"]
    .agg(["sum", "mean", "count"])
)

# Group by Category
print("\nCategory-wise Summary:")
print(
    df.groupby("Category")["Total_Sales"]
    .agg(["sum", "mean", "count"])
)

# Statistical description
print("\nStatistical Description:")
print(df.describe())

print("\nCleaned Dataset:")
print(df)

print("\nData Cleaning Completed Successfully!")