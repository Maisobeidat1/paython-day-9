import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Product": ["A", "A", "B", "B", "C"],
    "Revenue": [1000, 1200, 1500, 1300, 1100]
}
df = pd.DataFrame(data)

grouped = df.groupby("Product")["Revenue"].sum().reset_index()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))


monthly_revenue = df.groupby("Month")["Revenue"].sum().reset_index()
ax1.plot(monthly_revenue["Month"], monthly_revenue["Revenue"], marker='o', linestyle='-', color='blue')
ax1.set_title("Revenue Over Time")
ax1.set_ylabel("Revenue ($)")
ax1.grid(True)


ax2.bar(grouped["Product"], grouped["Revenue"], color=['red', 'green', 'purple'])
ax2.set_title("Revenue by Product")
ax2.set_ylabel("Revenue ($)")
ax2.set_xlabel("Product")
ax2.grid(True, axis='y')

plt.tight_layout()
plt.show()

print("💡 Business Impact: Enables stakeholders to see both overall trends and which products contribute most to revenue, guiding marketing and inventory decisions.")