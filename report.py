import shop_utils

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},
    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},
    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]


def totals(orders, free_from=None):
    """Return (total sales, total delivery) for all orders."""
    sales = 0
    delivery = 0
    for order in orders:
        value = shop_utils.order_total(order)
        sales += value
        delivery += shop_utils.delivery_charge(order["district"], value, free_from)
    return sales, delivery


# 1. Each order: products + delivery = total
print("--- Orders ---")
for order in orders:
    value = shop_utils.order_total(order)
    delivery = shop_utils.delivery_charge(order["district"])
    print(f"Order #{order['id']} ({order['customer']}, {order['district']}): "
          f"products ৳{value:,} + delivery ৳{delivery} = ৳{value + delivery:,}")

# 2. Totals
total_sales, total_delivery = totals(orders)
print("\n--- Totals ---")
print(f"Total sales: ৳{total_sales:,}")
print(f"Total delivery: ৳{total_delivery:,}")
print(f"Total collected: ৳{total_sales + total_delivery:,}")

# 3. Sales by product 
product_sales = {}
for order in orders:
    for item in order["items"]:
        name = item["name"]
        if name not in product_sales:
            product_sales[name] = {"qty": 0, "amount": 0}
        product_sales[name]["qty"] += item["qty"]
        product_sales[name]["amount"] += item["price"] * item["qty"]

print("\n--- Sales by product ---")
for name, data in product_sales.items():
    print(f"{name}: {data['qty']} sold (৳{data['amount']:,})")

# 4. Sales by district
district_sales = {}
for order in orders:
    district = order["district"]
    district_sales[district] = district_sales.get(district, 0) + shop_utils.order_total(order)

print("\n--- Sales by district ---")
for district, amount in district_sales.items():
    print(f"{district}: ৳{amount:,}")
best_district = max(district_sales, key=district_sales.get)
print(f"Best district: {best_district}")

# 5. Best customer
customer_spend = {}
for order in orders:
    name = order["customer"]
    customer_spend[name] = customer_spend.get(name, 0) + shop_utils.order_total(order)

best_customer = max(customer_spend, key=customer_spend.get)
print(f"\nBest customer: {best_customer} (৳{customer_spend[best_customer]:,})")

# 6. Biggest order
biggest = max(orders, key=shop_utils.order_total)
print(f"Biggest order: #{biggest['id']} (৳{shop_utils.order_total(biggest):,})")

# 7. Unique districts (set)
unique_districts = {order["district"] for order in orders}
print(f"Different districts: {len(unique_districts)}")

# ---- Bonus ----
print("\n--- Bonus: free delivery on orders of ৳1,500 or more ---")
sales, delivery = totals(orders, free_from=1500)
print(f"Total delivery: ৳{delivery:,}")
print(f"Total collected: ৳{sales + delivery:,}")

print("\n--- Products, highest to lowest amount ---")
ranked = sorted(product_sales.items(), key=lambda pair: pair[1]["amount"], reverse=True)
for name, data in ranked:
    print(f"{name}: {data['qty']} sold (৳{data['amount']:,})")