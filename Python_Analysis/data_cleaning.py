import pandas as pd
import numpy as np

print("Welcome to InsightIQ!")
print("Data Cleaning Project Started")

# Load the sales dataset

df = pd.read_csv("../Dataset/Global_Superstore2.csv", encoding="cp1252")

print(df.head())
# Check dataset size
print("Dataset Shape:", df.shape)
# Check missing values
print("Missing Values:")
print(df.isnull().sum())
# Check duplicate records
print("Duplicate Rows:", df.duplicated().sum())
# Check data types
print("Column Data Types:")
print(df.dtypes)
# Convert date columns into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%d-%m-%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%d-%m-%Y"
)

# Check updated data types
print("Updated Date Types:")
print(df[["Order Date", "Ship Date"]].dtypes)
# Statistical summary of numerical columns
print("Numerical Data Summary:")
print(df[["Sales", "Profit", "Quantity", "Discount", "Shipping Cost"]].describe())
# Count loss-making records
negative_profit = (df["Profit"] < 0).sum()

print("Records with Negative Profit:", negative_profit)
# Check zero and negative values
print("Zero Sales:", (df["Sales"] == 0).sum())
print("Negative Sales:", (df["Sales"] < 0).sum())

print("Zero Quantity:", (df["Quantity"] == 0).sum())
print("Negative Quantity:", (df["Quantity"] < 0).sum())
# Check discount values
print("Minimum Discount:", df["Discount"].min())
print("Maximum Discount:", df["Discount"].max())

print("Discount Greater Than 1:",
      (df["Discount"] > 1).sum())

print("Negative Discount:",
      (df["Discount"] < 0).sum())
# Check missing postal codes by country
missing_postal = df[df["Postal Code"].isnull()]

print("Countries with Missing Postal Codes:")
print(missing_postal["Country"].value_counts().head(10))
# Calculate missing values percentage
missing_percentage = (df.isnull().sum() / len(df)) * 100

print("Missing Values Percentage:")
print(missing_percentage[missing_percentage > 0])
# Save cleaned dataset
df.to_csv("../Dataset/Cleaned_Global_Superstore.csv", index=False)

print("Cleaned dataset saved successfully!")
# Export CSV without column headings for MySQL import
df.to_csv(
    "../Dataset/InsightIQ_MySQL_Import.csv",
    index=False,
    header=False
)

print("MySQL import file created successfully!")