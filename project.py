# Simple Sales Analysis Project (Without Dataset)

# Monthly sales data (in ₹)
months = ["January", "February", "March", "April", "May", "June"]
sales = [50000, 60000, 55000, 70000, 65000, 80000]

# 1. Total Sales
total_sales = sum(sales)

# 2. Average Sales
average_sales = total_sales / len(sales)

# 3. Highest Sales
highest_sales = max(sales)
highest_month = months[sales.index(highest_sales)]

# 4. Lowest Sales
lowest_sales = min(sales)
lowest_month = months[sales.index(lowest_sales)]

# 5. Display Results
print("----- Sales Analysis Report -----")
print("Total Sales: ₹", total_sales)
print("Average Monthly Sales: ₹", average_sales)
print("Highest Sales: ₹", highest_sales, "in", highest_month)
print("Lowest Sales: ₹", lowest_sales, "in", lowest_month)

# 6. Sales Performance Check
for i in range(len(months)):
    if sales[i] > average_sales:
        print(months[i], "performed ABOVE average.")
    else:
        print(months[i], "performed BELOW average.")