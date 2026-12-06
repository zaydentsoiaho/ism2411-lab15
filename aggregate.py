# ISM2411 Lab 15
# Zayden Tsoiaho

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

#Grouping would exclude the rows missing the regions or date used in the grouping.

# Exercise 1: Revenue by region
# Which region generates the most total revenue?
# Exercise 5: Seaborn replaces the Matplotlib bar chart.
# Seaborn accepts a DataFrame and column names directly instead
# of requiring separate Series for the x and y values.

region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)
print(region_revenue)

plt.figure(figsize=(8, 5))
sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="steelblue"
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# The south generates the most revenue at $605,454.95.

# Exercise 2: Monthly revenue trend
# Which month generates the most revenue?

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reset_index()
    .sort_values("month")
)

plt.figure(figsize=(8, 5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    color="green"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

average_monthly_revenue = monthly_revenue["revenue"].mean()
peak_month = monthly_revenue.loc[
    monthly_revenue["revenue"].idxmax()
]
percent_above_average = (
    (peak_month["revenue"] - average_monthly_revenue)
    / average_monthly_revenue * 100
)

print(f"Peak month: {int(peak_month['month'])}")
print(f"Peak monthly revenue: ${peak_month['revenue']:,.2f}")
print(f"Average monthly revenue: ${average_monthly_revenue:,.2f}")
print(f"Percentage above average: {percent_above_average:.2f}%")

# December generated $199,684.11, which is 26.48% above
# the average monthly revenue of $157,883.43.

# Exercise 3: Order size distribution
# How are order revenue amounts distributed?

plt.figure(figsize=(8, 5))
plt.hist(
    df["revenue"],
    bins=20,
    color="orange",
    edgecolor="black"
)
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()

print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")

# The distribution is right-skewed, so the median of $144.99
# better represents a typical order than the mean of $409.32,
# which is pulled upward by a small number of large orders.


# Exercise 4: Your own business question
# Which region has the highest average order value?
# A bar chart makes it easy to compare average order values
# across the four regions.

average_by_region = (
    df.groupby("region")["revenue"]
    .mean()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(
    average_by_region["region"],
    average_by_region["revenue"],
    color="purple"
)
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# North has the highest average order value at $454.00.


# Exercise 5 is completed in Exercise 1 using sns.barplot. and the comment there explains the difference from Matplotlib.


# Exercise 6: Multiple aggregations

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

region_summary["average_order_value"] = (
    region_summary["total_revenue"]
    / region_summary["order_count"]
)

print("\nRegional Summary:")
print(region_summary.round(2).to_string(index=False))

# South has the most orders with 1,465.
# North has the highest average order value at $454.00.


# Exercise 7 is completed with section comments and business questions before each chart.


# Self Assessment
# 1. The titles and labels make the charts easy to understand and adding dollar amounts 
# above the bars would make the exact values easier to see.

# 2. South had the highest revenue at $605,454.95. Across all regions december being the highest month had $199,684.11 in revenue, 
# 26.48% above the monthly average. the mean order size was $409.32 and median was $144.99. In addition the Large orders 
# pulled the mean up, so the median better represents a typical order.

# 3. I was unsure how to get exact amounts from the charts. Printing the grouped data helped me see the actual numbers.