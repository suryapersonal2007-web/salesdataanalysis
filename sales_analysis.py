
# =====================================================
# SALES DATA ANALYSIS AND BUSINESS INSIGHTS
# =====================================================

# 1. IMPORT LIBRARIES
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

# 2. LOAD DATASET
file_name = "Sales_January_2019.csv"

df = pd.read_csv(file_name)

print("\nDataset loaded successfully!")
print("\nFirst 5 Records:")
print(df.head())

# 3. DATASET INFORMATION
print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

# 4. DATA CLEANING
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove repeated header rows
df = df[df["Order Date"] != "Order Date"].copy()

# Convert columns into numeric values
df["Quantity Ordered"] = pd.to_numeric(
    df["Quantity Ordered"], errors="coerce"
)

df["Price Each"] = pd.to_numeric(
    df["Price Each"], errors="coerce"
)

# Remove invalid and missing records
df = df.dropna(subset=[
    "Order ID",
    "Product",
    "Quantity Ordered",
    "Price Each",
    "Order Date",
    "Purchase Address"
])

df = df[
    (df["Quantity Ordered"] > 0) &
    (df["Price Each"] >= 0)
].copy()

# Convert order date
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df = df.dropna(subset=["Order Date"])

print("\nData Cleaning Completed!")
print("Remaining Records:", len(df))

# 5. CALCULATE TOTAL SALES
df["Sales"] = (
    df["Quantity Ordered"] * df["Price Each"]
)

total_sales = df["Sales"].sum()

print("\nTotal Sales Revenue: $", round(total_sales, 2))

# 6. MONTHLY SALES ANALYSIS
df["Month"] = df["Order Date"].dt.month

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

best_month = monthly_sales.idxmax()

month_name = pd.to_datetime(
    str(best_month), format="%m"
).strftime("%B")

print("\nBest Sales Month:", month_name)

# 7. TOP SELLING PRODUCTS
top_products = (
    df.groupby("Product")["Quantity Ordered"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 5 Selling Products:")
print(top_products.head(5))

# 8. CITY-WISE SALES ANALYSIS
df["City"] = (
    df["Purchase Address"]
    .str.split(",")
    .str[1]
    .str.strip()
)

city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCity-wise Sales:")
print(city_sales)

best_city = city_sales.idxmax()

print("\nHighest Sales City:", best_city)

# 9. PRODUCT REVENUE ANALYSIS
product_revenue = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 5 Products by Revenue:")
print(product_revenue.head(5))

# 10. DATA VISUALIZATION
plt.figure(figsize=(15, 10))

# Monthly Sales Chart
plt.subplot(2, 2, 1)

monthly_sales.sort_index().plot(
    kind="line", marker="o"
)

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.grid(True)

# Top Selling Products Chart
plt.subplot(2, 2, 2)

top_products.head(5).plot(
    kind="bar", color="green"
)

plt.title("Top 5 Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=30)

# City-wise Sales Chart
plt.subplot(2, 2, 3)

city_sales.plot(
    kind="bar", color="orange"
)

plt.title("City-wise Sales Analysis")
plt.xlabel("City")
plt.ylabel("Sales ($)")
plt.xticks(rotation=45)

# Business Insights
plt.subplot(2, 2, 4)

plt.text(0.1, 0.8,
         f"Total Revenue: ${total_sales:,.2f}",
         fontsize=12)

plt.text(0.1, 0.6,
         f"Best Sales Month: {month_name}",
         fontsize=12)

plt.text(0.1, 0.4,
         f"Highest Sales City: {best_city}",
         fontsize=12)

plt.text(0.1, 0.2,
         f"Top Product: {top_products.index[0]}",
         fontsize=12)

plt.title("Business Insights")
plt.axis("off")

plt.tight_layout()

# Save dashboard image
plt.savefig("output.png", dpi=300)

plt.show()

# 11. FINAL REPORT
print("\n======================================")
print("       FINAL SALES ANALYSIS REPORT")
print("======================================")

print("Total Revenue        : $", round(total_sales, 2))
print("Best Sales Month    :", month_name)
print("Highest Sales City  :", best_city)
print("Top Selling Product :", top_products.index[0])
print("Total Orders         :", df["Order ID"].nunique())
print("Total Products       :", df["Product"].nunique())

print("======================================")
print("\nSales Analysis Completed Successfully!")
print("Dashboard saved as output.png")
