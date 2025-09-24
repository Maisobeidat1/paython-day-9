import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
revenue = [1000, 1100, 1200, 1400, 1600]

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.plot(months, revenue, marker='o', color='red')  # خط مع نقاط حمراء
plt.title("❌ BROKEN: Hides Growth")
plt.grid(True)


plt.subplot(1, 2, 2)
plt.plot(months, revenue, marker='o', color='green')
plt.title("✅ FIXED: True Growth")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.ylim(0, max(revenue) + 200)
plt.grid(True)

plt.tight_layout()
plt.show()

print("💡 Business Impact: Investors can now see the true growth trend, increasing trust and reducing misinterpretation of company performance.")