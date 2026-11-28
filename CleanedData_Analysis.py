#EDA

import pandas as pd
import numpy as np

# Cleaned Dataset Loaded

df = pd.read_csv("FMCG_Cleaned.csv")

print("Cleaned Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

#1. Category Wise Sales Performance 

print("\nCategory Wise Sales Performance")

category_sales = df.groupby("Category").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Units_Sold=("Units", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Margin=("Margin", "sum")
)

# Calculate overall margin percentage for each category
category_sales["Margin_Percentage"] = (
    category_sales["Total_Margin"] /
    category_sales["Total_Revenue"]
) * 100

# Sort categories by revenue
category_sales = category_sales.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nCategory-wise Sales Summary:")
print(category_sales.round(2))

#2. Brand Wise Performance Analysis
print("-"*50)
print("Brand-Wise Performance")

brand_analysis= df.groupby("Brand").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Units_Sold=("Units", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Margin=("Margin", "sum")
)
brand_analysis["Margin_Percentage"] = (
    brand_analysis["Total_Margin"] /
    brand_analysis["Total_Revenue"]
) * 100
brand_analysis = brand_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nBrand-wise Performance Summary:")
print(brand_analysis.round(2))

# 3.City-wise Market Performance
print("-"*50)
print("City-Wise Market Performance")

city_analysis = df.groupby("City").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Units_Sold=("Units", "sum"),
    Total_Margin=("Margin", "sum"),
    Total_Transactions=("Invoice_ID", "count")
)

city_analysis["Margin_Percentage"] = (
    city_analysis["Total_Margin"] /
    city_analysis["Total_Revenue"]
) * 100

city_analysis = city_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nCity-wise Performance Summary:")
print(city_analysis.round(2))


#4. Channel-Wise Sales Performance
print("-"*50)
print("\nChannel-Wise Sales Performance")

channel_analysis = df.groupby("Channel").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Units_Sold=("Units", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Margin=("Margin", "sum"),
    Total_Records=("Invoice_ID", "count")
)

channel_analysis["Margin_Percentage"] = (
    channel_analysis["Total_Margin"] /
    channel_analysis["Total_Revenue"]
) * 100

channel_analysis = channel_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nChannel-wise Performance:")
print(channel_analysis.round(2))

#5. Customer Loyalty Analysis
print("-"*50)
loyalty_analysis = df.groupby("Loyalty_Flag").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Units_Sold=("Units", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Margin=("Margin", "sum"),
    Total_Records=("Invoice_ID", "count")
)

loyalty_analysis["Margin_Percentage"] = (
    loyalty_analysis["Total_Margin"] /
    loyalty_analysis["Total_Revenue"]
) * 100

loyalty_analysis["Average_Revenue_Per_Record"] = (
    loyalty_analysis["Total_Revenue"] /
    loyalty_analysis["Total_Records"]
)

print("\nLoyalty-wise Performance:")
print(loyalty_analysis.round(2))

#6. Payment Mode Analysis
print("-"*50)
payment_analysis = df.groupby("Payment_Mode").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Units_Sold=("Units", "sum"),
    Total_Margin=("Margin", "sum"),
    Total_Records=("Invoice_ID", "count")
)

payment_analysis["Revenue_Percentage"] = (
    payment_analysis["Total_Revenue"] /
    payment_analysis["Total_Revenue"].sum()
) * 100

payment_analysis["Margin_Percentage"] = (
    payment_analysis["Total_Margin"] /
    payment_analysis["Total_Revenue"]
) * 100

payment_analysis = payment_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nPayment Mode Performance:")
print(payment_analysis.round(2))

#7. Inventory Anlaysis
print("-"*50)
# Identify records at or below reorder level
df["Reorder_Status"] = np.where(
    df["Stock_On_Hand"] <= df["Reorder_Level"],
    "Reorder Required",
    "Stock Above Reorder Level"
)

inventory_analysis = df.groupby("Category").agg(
    Average_Stock=("Stock_On_Hand", "mean"),
    Average_Reorder_Level=("Reorder_Level", "mean"),
    Average_Lead_Time=("Lead_Time_Days", "mean"),
    Total_Records=("Invoice_ID", "count"),
    Reorder_Required=("Reorder_Status",
                      lambda x: (x == "Reorder Required").sum())
)

inventory_analysis["Reorder_Percentage"] = (
    inventory_analysis["Reorder_Required"] /
    inventory_analysis["Total_Records"]
) * 100

inventory_analysis = inventory_analysis.sort_values(
    by="Reorder_Percentage",
    ascending=False
)

print("\nCategory-wise Inventory Analysis:")
print(inventory_analysis.round(2))

#8. Monthly Sales Trend
print("-"*50)

# Restore datetime format after loading CSV
df["Invoice_Date"] = pd.to_datetime(
    df["Invoice_Date"],
    format="%Y-%m-%d %H:%M:%S",
    errors="coerce"
)

# Extract month from Invoice_Date
df["Month"] = df["Invoice_Date"].dt.month

# Monthly sales aggregation
monthly_analysis = df.groupby("Month").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Units_Sold=("Units", "sum"),
    Total_Cost=("Cost", "sum"),
    Total_Margin=("Margin", "sum"),
    Total_Transactions=("Invoice_ID", "count")
)

# Calculate monthly gross margin percentage
monthly_analysis["Margin_Percentage"] = (
    monthly_analysis["Total_Margin"] /
    monthly_analysis["Total_Revenue"]
) * 100

# Calculate revenue contribution
monthly_analysis["Revenue_Percentage"] = (
    monthly_analysis["Total_Revenue"] /
    monthly_analysis["Total_Revenue"].sum()
) * 100

# Display monthly performance
print("\nMonthly Sales Performance:")
print(monthly_analysis.round(2))

# Identify highest and lowest revenue months
highest_month = monthly_analysis["Total_Revenue"].idxmax()
lowest_month = monthly_analysis["Total_Revenue"].idxmin()

month_names = {
    1: "January", 2: "February", 3: "March",
    4: "April", 5: "May", 6: "June",
    7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December"
}

print("\nHighest Revenue Month:",
      month_names[highest_month])

print("Highest Monthly Revenue:",
      round(monthly_analysis.loc[highest_month, "Total_Revenue"], 2))

print("\nLowest Revenue Month:",
      month_names[lowest_month])

print("Lowest Monthly Revenue:",
      round(monthly_analysis.loc[lowest_month, "Total_Revenue"], 2))

print("\nMonthly Analysis Completed Successfully!")
