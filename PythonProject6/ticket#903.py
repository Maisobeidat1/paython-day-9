import matplotlib.pyplot as plt
import pandas as pd


data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Revenue": [1000, 1200, 1500, 1300, 3000]
}
df = pd.DataFrame(data)
df["Month_Num"] = range(1, len(df)+1)

plt.figure(figsize=(12, 4))


plt.subplot(1, 2, 1)
plt.hist(df["Revenue"], bins=5, edgecolor='black', color='skyblue')
plt.title("Revenue Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.grid(True, axis='y')


plt.subplot(1, 2, 2)
plt.scatter(df["Month_Num"], df["Revenue"], color='green', s=100, edgecolor='black')
plt.title("Revenue vs. Month")
plt.xlabel("Month Number")
plt.ylabel("Revenue ($)")
plt.grid(True)

plt.tight_layout()
plt.show()

print("💡 Business Impact: Histogram revealed potential outliers and revenue variability; scatter plot shows which months deviate significantly, helping assess financial risk and plan strategies.")