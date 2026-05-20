import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv(r"C:\Users\Dilax G\Desktop\Superstore.csv")

# Fix date
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Month"] = df["Order Date"].dt.to_period("M")

# KPIs
total_sales = df["Sales"].sum()
best_category = df.groupby("Category")["Sales"].sum().idxmax()
best_region = df.groupby("Region")["Sales"].sum().idxmax()
avg_monthly_sales = df.groupby("Month")["Sales"].sum().mean()

# Charts data
monthly_sales = df.groupby("Month")["Sales"].sum()
category_sales = df.groupby("Category")["Sales"].sum()
region_sales = df.groupby("Region")["Sales"].sum()
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

# Dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

monthly_sales.plot(kind="line", ax=axes[0,0])
axes[0,0].set_title("Monthly Sales Trend")

category_sales.plot(kind="bar", ax=axes[0,1])
axes[0,1].set_title("Sales by Category")

region_sales.plot(kind="bar", ax=axes[1,0])
axes[1,0].set_title("Sales by Region")

top_products.plot(kind="barh", ax=axes[1,1])
axes[1,1].set_title("Top 10 Products")

# KPI text
plt.figtext(0.1, 0.98, f"Total Sales: ${total_sales:,.2f}", fontsize=10)
plt.figtext(0.35, 0.98, f"Best Category: {best_category}", fontsize=10)
plt.figtext(0.60, 0.98, f"Best Region: {best_region}", fontsize=10)
plt.figtext(0.82, 0.98, f"Avg Monthly Sales: ${avg_monthly_sales:,.2f}", fontsize=10)

plt.tight_layout()
plt.savefig("sales_dashboard.png")
plt.show()