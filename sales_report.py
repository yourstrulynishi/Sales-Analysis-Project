# Sales Analysis Project (Product-Based)

# Product sales data (in ₹)
products = {
    "Laptop": 75000,
    "Mobile": 50000,
    "Tablet": 30000,
    "Headphones": 15000,
    "Smartwatch": 20000
}

print("----- Product Sales Analysis Report -----")

# 1. Total Sales
total_sales = sum(products.values())
print("Total Sales: ₹", total_sales)

# 2. Average Sales
average_sales = total_sales / len(products)
print("Average Product Sales: ₹", average_sales)

# 3. Highest Selling Product
highest_product = max(products, key=products.get)
print("Highest Selling Product:", highest_product, "- ₹", products[highest_product])

# 4. Lowest Selling Product
lowest_product = min(products, key=products.get)
print("Lowest Selling Product:", lowest_product, "- ₹", products[lowest_product])

# 5. Performance Check
print("\nProduct Performance:")
for product, sale in products.items():
    if sale > average_sales:
        print(product, "is performing ABOVE average.")
    else:
        print(product, "is performing BELOW average.")