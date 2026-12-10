
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/Nassau_Candy_Cleaned.csv",
    parse_dates=["Order Date", "Ship Date"]
)


# Display dataset information

print("CLEANED DATASET SHAPE:")
print(df.shape)

print("\nFIRST 5 ROWS:")
print(df.head())


# BUSINESS PERFORMANCE ANALYSIS

# Calculate Total Sales
total_sales = df["Sales"].sum()

# Calculate Total Profit
total_profit = df["Gross Profit"].sum()

# Calculate Total Units Sold
total_units = df["Units"].sum()

# Calculate Total Orders
total_orders = df["Order ID"].nunique()

# Display Results
print("\n===== BUSINESS PERFORMANCE =====")

print("Total Sales:", round(total_sales, 2))

print("Total Profit:", round(total_profit, 2))

print("Total Units Sold:", total_units)

print("Total Orders:", total_orders)


# PRODUCT ANALYSIS

# Sales by Product
product_sales = df.groupby("Product Name")["Sales"].sum()

# Top 10 Products by Sales
top_products = product_sales.sort_values(
    ascending=False
).head(10)

print("\n===== TOP 10 PRODUCTS BY SALES =====")
print(top_products)

# Profit by Product
product_profit = df.groupby("Product Name")["Gross Profit"].sum()

# Top 10 Products by Profit
top_profit_products = product_profit.sort_values(
    ascending=False
).head(10)

print("\n===== TOP 10 PRODUCTS BY PROFIT =====")
print(top_profit_products)


# REGION-WISE BUSINESS PERFORMANCE

region_analysis = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# Sort regions by sales
region_analysis = region_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print("\n===== REGION-WISE PERFORMANCE =====")
print(region_analysis)


# REGION-WISE SALES CHART

plt.figure(figsize=(10, 6))

plt.bar(
    region_analysis["Region"],
    region_analysis["Total_Sales"]
)

plt.title("Region-wise Sales Performance")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("reports/region_sales_chart.png")

plt.show()


# Save regional analysis
region_analysis.to_csv(
    "reports/region_performance.csv",
    index=False
)

print("\nRegion analysis saved successfully!")


# PRODUCT-WISE PERFORMANCE ANALYSIS

product_analysis = df.groupby("Product Name").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum")
).reset_index()

# Sort by profit
product_analysis = product_analysis.sort_values(
    by="Total_Profit",
    ascending=False
)

print("\n===== PRODUCT-WISE PERFORMANCE =====")
print(product_analysis)

# Save product analysis
product_analysis.to_csv(
    "reports/product_performance.csv",
    index=False
)

print("\nProduct analysis saved successfully!")


# TOP 10 PRODUCTS BY PROFIT CHART

top_products = product_analysis.sort_values(
    by="Total_Profit",
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))

plt.barh(
    top_products["Product Name"],
    top_products["Total_Profit"]
)

plt.title("Top 10 Products by Profit")
plt.xlabel("Total Profit")
plt.ylabel("Product Name")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig("reports/top_products_profit.png")

plt.show()



# SHIP MODE ANALYSIS

ship_analysis = df.groupby("Ship Mode").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# Sort by sales
ship_analysis = ship_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print("\n===== SHIP MODE PERFORMANCE =====")
print(ship_analysis)

# Save shipping analysis
ship_analysis.to_csv(
    "reports/ship_mode_performance.csv",
    index=False
)

print("\nShip mode analysis saved successfully!")


# SHIP MODE SALES CHART

plt.figure(figsize=(10, 6))

plt.bar(
    ship_analysis["Ship Mode"],
    ship_analysis["Total_Sales"]
)

plt.title("Sales by Shipping Mode")
plt.xlabel("Ship Mode")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("reports/ship_mode_sales.png")

plt.show()


# CUSTOMER-WISE PERFORMANCE ANALYSIS

customer_analysis = df.groupby("Customer ID").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# Sort customers by sales
customer_analysis = customer_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print("\n===== TOP 10 CUSTOMERS BY SALES =====")
print(customer_analysis.head(10))

# Sort customers by profit
top_profit_customers = customer_analysis.sort_values(
    by="Total_Profit",
    ascending=False
)

print("\n===== TOP 10 CUSTOMERS BY PROFIT =====")
print(top_profit_customers.head(10))

# Save customer analysis
customer_analysis.to_csv(
    "reports/customer_performance.csv",
    index=False
)

print("\nCustomer analysis saved successfully!")


# TOP 10 CUSTOMERS BY SALES CHART

top_customers = customer_analysis.sort_values(
    by="Total_Sales",
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))

plt.barh(
    top_customers["Customer ID"].astype(str),
    top_customers["Total_Sales"]
)

plt.title("Top 10 Customers by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Customer ID")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig("reports/top_customers_sales.png")

plt.show()



# MONTHLY SALES ANALYSIS

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_analysis = df.groupby("Month").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# Convert Month into string
monthly_analysis["Month"] = monthly_analysis["Month"].astype(str)

# Sort by month
monthly_analysis = monthly_analysis.sort_values(
    by="Month"
)

print("\n===== MONTHLY SALES PERFORMANCE =====")
print(monthly_analysis.to_string(index=False))

# Save monthly analysis
monthly_analysis.to_csv(
    "reports/monthly_sales_performance.csv",
    index=False
)

print("\nMonthly analysis saved successfully!")


# MONTHLY SALES TREND CHART

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_analysis["Month"],
    monthly_analysis["Total_Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()

plt.savefig("reports/monthly_sales_trend.png")

plt.show()



print("\n===== DATE VALIDATION =====")

print("Order Date Range:")
print(df["Order Date"].min(), "to", df["Order Date"].max())

print("\nShip Date Range:")
print(df["Ship Date"].min(), "to", df["Ship Date"].max())

print("\nOrder Year Distribution:")
print(df["Order Date"].dt.year.value_counts().sort_index())

print("\nShipping Days Summary:")
print((df["Ship Date"] - df["Order Date"]).dt.days.describe())

