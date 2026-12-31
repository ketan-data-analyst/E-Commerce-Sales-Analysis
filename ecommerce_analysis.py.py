import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("Dataset/ecommerce_sales_500.csv")

# Display First 5 Rows
print("\nFirst 5 Records:")
print(df.head())

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Total Rows and Columns
print("\nShape of Dataset:")
print(df.shape)
# Basic Dataset Analysis

print("\nTotal Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())
# Data Cleaning

print("\nBefore Cleaning:")
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())

# Remove Duplicate Records
df = df.drop_duplicates()

# Remove Rows with Missing Values
df = df.dropna()

print("\nAfter Cleaning:")
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())

print("\nCleaned Dataset Shape:")
print(df.shape)
# Feature Engineering

df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

df["Total_Cost"] = df["Quantity"] * df["Unit_Cost"]

df["Profit"] = df["Total_Sales"] - df["Total_Cost"]

print("\nNew Columns Added Successfully!")

print(df[["Product", "Quantity", "Total_Sales", "Total_Cost", "Profit"]].head(10))
# Overall Business Performance

total_sales = df["Total_Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
average_sales = df["Total_Sales"].mean()

print("\n========== BUSINESS KPI REPORT ==========")

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)
print("Average Order Value:", round(average_sales, 2))

print("=========================================")
# Category-wise Analysis

category_analysis = (
    df.groupby("Category")
    .agg(
        Total_Sales=("Total_Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Quantity=("Quantity", "sum"),
    )
    .reset_index()
)

category_analysis = category_analysis.sort_values(by="Total_Sales", ascending=False)

print("\n========== CATEGORY ANALYSIS ==========")
print(category_analysis)
# Region-wise Analysis

region_analysis = (
    df.groupby("Region")
    .agg(
        Total_Sales=("Total_Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order_ID", "nunique"),
    )
    .reset_index()
)

region_analysis = region_analysis.sort_values(by="Total_Sales", ascending=False)

print("\n========== REGION ANALYSIS ==========")
print(region_analysis)
# Top 10 Products Analysis

top_products = (
    df.groupby("Product")
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Sales=("Total_Sales", "sum"),
        Total_Profit=("Profit", "sum"),
    )
    .reset_index()
)

top_products = top_products.sort_values(by="Total_Quantity", ascending=False).head(10)

print("\n========== TOP 10 PRODUCTS ==========")
print(top_products)
# Monthly Sales Analysis

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_analysis = (
    df.groupby("Month")
    .agg(
        Total_Sales=("Total_Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order_ID", "nunique"),
    )
    .reset_index()
)

print("\n========== MONTHLY ANALYSIS ==========")
print(monthly_analysis)
# Monthly Sales Visualization

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_analysis["Month"].astype(str), monthly_analysis["Total_Sales"], marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()
# Category-wise Sales Chart

plt.figure(figsize=(10, 5))

plt.bar(category_analysis["Category"], category_analysis["Total_Sales"])

plt.title("Category-wise Sales Analysis")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()
# Region-wise Sales Chart

plt.figure(figsize=(9, 5))

plt.bar(region_analysis["Region"], region_analysis["Total_Sales"])

plt.title("Region-wise Sales Performance")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.show()
# Profit vs Sales Chart

plt.figure(figsize=(10, 5))

x = range(len(category_analysis))

plt.bar(x, category_analysis["Total_Sales"], label="Sales")

plt.bar(x, category_analysis["Total_Profit"], label="Profit")

plt.title("Category-wise Sales vs Profit")
plt.xlabel("Category")
plt.ylabel("Amount")

plt.xticks(x, category_analysis["Category"], rotation=30)
plt.legend()

plt.tight_layout()
plt.show()
# Category-wise Sales Pie Chart

plt.figure(figsize=(8, 8))

plt.pie(
    category_analysis["Total_Sales"],
    labels=category_analysis["Category"],
    autopct="%1.1f%%",
    startangle=90,
)

plt.title("Category-wise Sales Contribution")

plt.tight_layout()
plt.show()
# Correlation Heatmap

correlation_data = df[
    ["Quantity", "Unit_Price", "Unit_Cost", "Total_Sales", "Total_Cost", "Profit"]
]

correlation_matrix = correlation_data.corr()

plt.figure(figsize=(10, 7))

sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f")

plt.title("E-Commerce Data Correlation Heatmap")

plt.tight_layout()
plt.show()
# Top 10 Customers Analysis

top_customers = (
    df.groupby("Customer_Name")
    .agg(
        Total_Purchase=("Total_Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order_ID", "nunique"),
    )
    .reset_index()
)

top_customers = top_customers.sort_values(by="Total_Purchase", ascending=False).head(10)

print("\n========== TOP 10 CUSTOMERS ==========")
print(top_customers)

# Visualization

plt.figure(figsize=(11, 6))

plt.barh(top_customers["Customer_Name"], top_customers["Total_Purchase"])

plt.title("Top 10 Customers by Purchase")
plt.xlabel("Total Purchase")
plt.ylabel("Customer Name")
plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()
# Save Cleaned Dataset

df.to_csv("Dataset/ecommerce_sales_cleaned.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")
