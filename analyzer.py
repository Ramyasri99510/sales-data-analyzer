import pandas as pd
import matplotlib.pyplot as plt

# ── Load Data ──
df = pd.read_csv("sales_data.csv")

print("=" * 40)
print("       SALES DATA ANALYZER")
print("=" * 40)

# ── Basic Stats ──
print(f"\nTotal Revenue:  Rs. {df['revenue'].sum():,}")
print(f"Average Revenue: Rs. {df['revenue'].mean():,.0f}")
print(f"Highest Sale:   Rs. {df['revenue'].max():,}")
print(f"Lowest Sale:    Rs. {df['revenue'].min():,}")

# ── Top Product ──
top_product = df.groupby("product")["revenue"].sum().idxmax()
print(f"\nTop Selling Product: {top_product}")

# ── Best Region ──
best_region = df.groupby("region")["revenue"].sum().idxmax()
print(f"Best Performing Region: {best_region}")

# ── Monthly Trend ──
monthly = df.groupby("month")["revenue"].sum()
print("\nMonthly Revenue:")
for month, rev in monthly.items():
    print(f"  {month}: Rs. {rev:,}")

# ── Bar Chart: Revenue by Product ──
product_revenue = df.groupby("product")["revenue"].sum()
plt.figure(figsize=(6, 4))
product_revenue.plot(kind="bar", color=["#4C72B0", "#DD8452", "#55A868"])
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig("product_revenue.png")
plt.close()
print("\nChart saved: product_revenue.png")

# ── Line Chart: Monthly Trend ──
months_order = ["January","February","March","April","May","June"]
monthly_ordered = monthly.reindex(months_order)
plt.figure(figsize=(6, 4))
monthly_ordered.plot(kind="line", marker="o", color="#4C72B0")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.tight_layout()
plt.savefig("monthly_trend.png")
plt.close()
print("Chart saved: monthly_trend.png")

# ── Save Summary ──
with open("summary.txt", "w") as f:
    f.write("SALES SUMMARY\n")
    f.write("=" * 40 + "\n")
    f.write(f"Total Revenue: Rs. {df['revenue'].sum():,}\n")
    f.write(f"Top Product: {top_product}\n")
    f.write(f"Best Region: {best_region}\n")
print("Summary saved: summary.txt")

print("\n" + "=" * 40)
print("Analysis Complete!")
print("=" * 40)