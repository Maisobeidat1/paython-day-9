import matplotlib.pyplot as plt

products = ["Product A", "Product B", "Product C"]
revenue = [3700, 2800, 1500]


colors = ['#4CAF50', '#2196F3', '#FFC107']
explode = (0.1, 0, 0)
plt.figure(figsize=(8, 8))
plt.pie(
    revenue,
    labels=products,
    autopct='%1.1f%%',
    startangle=140,
    colors=colors,
    explode=explode,
    shadow=True
)
plt.title("Revenue Share by Product", fontsize=16, fontweight='bold')
plt.axis('equal')
plt.show()