import csv 

# Read and convert the data
sales = []
with open("sales_data.csv", "r") as file: 
    reader = csv.DictReader(file)
    for row in reader:
        row["quantity"] = int(row["quantity"])
        row["price"] = float(row["price"])
        sales.append(row)

print(f"Loaded {len(sales)} rows")    

# Calculate total revenue
total_revenue = sum(row["quantity"] * row["price"] for row in sales)

# Revenue and quantity per product
product_stats = {}
for row in sales:
    product = row["product"]
    if product not in product_stats:
        product_stats[product] = {"total_quantity": 0, "total_revenue": 0.0}
    product_stats[product]["total_quantity"] += row["quantity"]
    product_stats[product]["total_revenue"] += row["quantity"] * row["price"]

# Build daily revenue totals
daily_revenue = {}
for row in sales:
    date = row["date"]
    if date not in daily_revenue:
        daily_revenue[date] = 0.0
    daily_revenue[date] += row["quantity"] * row["price"]

# Find the day with highest revenue
best_day = None
best_revenue = 0
for date, revenue in daily_revenue.items():
    if revenue > best_revenue:
        best_revenue = revenue
        best_day = date

# Write sales_report.txt
with open("sales_report.txt", "w") as file:
    file.write("SALES REPORT\n")
    file.write("=" * 40 + "\n\n")
    file.write(f"Total revenue: ${total_revenue:.2f}\n")
    file.write(f"Best day: {best_day} (${best_revenue:.2f})\n\n")

    file.write("BY PRODUCT\n")
    for product, stats in product_stats.items():
        file.write(f"  {product}:\n")
        file.write(f"    Revenue: ${stats['total_revenue']:.2f}\n")
        file.write(f"    Quantity sold: {stats['total_quantity']}\n")

print("Report written to sales_report.txt")

# Write product_summary.csv
with open("product_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["product", "total_quantity", "total_revenue"])
    writer.writeheader()

    for product, stats in product_stats.items():
        writer.writerow({
            "product": product,
            "total_quantity": stats["total_quantity"],
            "total_revenue": round(stats["total_revenue"], 2)
        })

print("Summary written to product_summary.csv")