# E-Commerce Sales Analysis Project

# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create a sample dataset (you can replace this with a real dataset)
data = {
    'OrderID': range(1, 21),
    'Product': ['Laptop', 'Phone', 'Tablet', 'Headphones', 'Laptop'] * 4,
    'Category': ['Electronics', 'Electronics', 'Electronics', 'Accessories', 'Electronics'] * 4,
    'Price': [700, 300, 200, 50, 800] * 4,
    'Quantity': [1, 2, 1, 3, 1] * 4,
    'OrderDate': pd.date_range(start='2024-01-01', periods=20, freq='D')
}

# Create DataFrame
df = pd.DataFrame(data)

# Step 2: Data Cleaning
df['Revenue'] = df['Price'] * df['Quantity']

# Step 3: Basic Analysis
print("\nTotal Revenue:", df['Revenue'].sum())
print("\nTop Selling Products:")
print(df.groupby('Product')['Quantity'].sum().sort_values(ascending=False))

print("\nRevenue by Category:")
print(df.groupby('Category')['Revenue'].sum())

# Step 4: Time-based Analysis
df['Month'] = df['OrderDate'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Revenue'].sum()

# Step 5: Visualization

# 1. Bar Chart - Revenue by Product
product_revenue = df.groupby('Product')['Revenue'].sum()
product_revenue.plot(kind='bar')
plt.title('Revenue by Product')
plt.xlabel('Product')
plt.ylabel('Revenue')
plt.show()

# 2. Line Chart - Monthly Revenue
monthly_sales.plot(kind='line', marker='o')
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.show()

# 3. Pie Chart - Category Distribution
category_revenue = df.groupby('Category')['Revenue'].sum()
category_revenue.plot(kind='pie', autopct='%1.1f%%')
plt.title('Revenue Share by Category')
plt.ylabel('')
plt.show()

# Step 6: Insights
print("\nInsights:")
print("- Identify which product generates the most revenue.")
print("- Observe monthly sales trends.")
print("- Understand category contribution to total revenue.")

# Done! Replace dataset with real-world data for better insights.
