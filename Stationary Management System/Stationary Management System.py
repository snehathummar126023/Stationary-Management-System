import json
import os
import random
from datetime import datetime

# ================= SHOP DETAILS =================
SHOP_NAME = "Neish Stationery Mart"
SHOP_ADDRESS = "Rajkot, Gujarat"
SHOP_PHONE = "+91 9876543210"

PRODUCT_FILE = "products.json"
SOLD_FILE = "sold_items.json"
SALES_FILE = "sales.json"

# ================= DEFAULT PRODUCTS =================
default_products = {
    "P101": {"name": "Pen", "category": "Writing", "price": 10, "quantity": 50},
    "P102": {"name": "Notebook", "category": "Books", "price": 40, "quantity": 30},
    "P103": {"name": "Pencil", "category": "Writing", "price": 10, "quantity": 100},
    "P104": {"name": "Eraser", "category": "Writing", "price": 10, "quantity": 60},
    "P105": {"name": "Sharpener", "category": "Writing", "price": 12, "quantity": 45},
    "P106": {"name": "Scale", "category": "Office", "price": 15, "quantity": 25},
    "P107": {"name": "Marker", "category": "Writing", "price": 20, "quantity": 35},
    "P108": {"name": "Highlighter", "category": "Writing", "price": 25, "quantity": 20},
    "P109": {"name": "Glue Stick", "category": "Office", "price": 30, "quantity": 18},
    "P110": {"name": "File Folder", "category": "Office", "price": 35, "quantity": 22},
    "P111": {"name": "Stapler", "category": "Office", "price": 60, "quantity": 10},
    "P112": {"name": "Stapler Pins", "category": "Office", "price": 20, "quantity": 40},
    "P113": {"name": "Chart Paper", "category": "Books", "price": 15, "quantity": 70},
    "P114": {"name": "Sketch Pen Set", "category": "Writing", "price": 80, "quantity": 15},
    "P115": {"name": "Calculator", "category": "Office", "price": 250, "quantity": 12}
}

# ================= LOAD FUNCTION =================
def load_data(file, default):
    if os.path.exists(file):
        try:
            with open(file, "r") as f:
                return json.load(f)
        except:
            return default
    return default

products = load_data(PRODUCT_FILE, {})
sold_items = load_data(SOLD_FILE, {})
sales = load_data(SALES_FILE, [])

# Merge default products safely
for pid, data in default_products.items():
    if pid not in products:
        products[pid] = data

# Fix missing category
for pid in products:
    if "category" not in products[pid]:
        products[pid]["category"] = "General"

def save_all():
    with open(PRODUCT_FILE, "w") as f:
        json.dump(products, f, indent=4)
    with open(SOLD_FILE, "w") as f:
        json.dump(sold_items, f, indent=4)
    with open(SALES_FILE, "w") as f:
        json.dump(sales, f, indent=4)

def generate_bill():
    return "BILL" + str(random.randint(1000, 9999))

print("\n====================================")
print("      WELCOME TO STATIONERY SHOP")
print("====================================")

while True:
    print("\n----- MAIN MENU -----")
    print("1. Add Product")
    print("2. View Products")
    print("3. Sell Products")
    print("4. Check Stock")
    print("5. Selling List")
    print("6. Sales Report")
    print("7. Search Product")
    print("8. Update Product Price")
    print("9. Delete Product")
    print("10. Exit")

    choice = input("Enter your choice: ")

    # 1 Add Product
    if choice == "1":
        pid = input("Enter Product ID: ")
        if pid in products:
            print("Product ID already exists!")
        else:
            name = input("Enter Name: ")
            category = input("Enter Category: ")
            price = float(input("Enter Price: "))
            qty = int(input("Enter Quantity: "))
            products[pid] = {"name": name, "category": category, "price": price, "quantity": qty}
            save_all()
            print("Product Added Successfully!")

    # 2 View Products
    elif choice == "2":
        print("\n========== PRODUCT LIST ==========")
        for i, (pid, data) in enumerate(sorted(products.items()), 1):
            print(f"\n{i}. {pid}")
            print("Name:", data["name"])
            print("Category:", data["category"])
            print("Price:", data["price"])
            print("Stock:", data["quantity"])
        print("Total Products:", len(products))

    # 3 Sell Products
    elif choice == "3":
        cart = {}
        bill_no = generate_bill()
        date_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        while True:
            pid = input("Enter Product ID (or done): ")
            if pid.lower() == "done":
                break
            if pid not in products:
                print("Product not found!")
                continue
            qty = int(input("Enter Quantity: "))
            if qty > products[pid]["quantity"]:
                print("Not enough stock!")
                continue

            products[pid]["quantity"] -= qty
            cart[pid] = {"name": products[pid]["name"], "price": products[pid]["price"], "quantity": qty}

            if pid in sold_items:
                sold_items[pid]["quantity"] += qty
            else:
                sold_items[pid] = {"name": products[pid]["name"], "price": products[pid]["price"], "quantity": qty}

        if cart:
            total = 0
            print("\n===== BILL =====")
            print("Bill No:", bill_no)
            print("Date:", date_time)
            for item in cart.values():
                item_total = item["price"] * item["quantity"]
                total += item_total
                print(item["name"], "|", item["quantity"], "x", item["price"], "=", item_total)

            gst = total * 0.18
            grand = total + gst
            print("Subtotal:", total)
            print("GST:", round(gst,2))
            print("Grand Total:", round(grand,2))

            sales.append({"bill_no": bill_no, "date": date_time, "amount": grand})
            save_all()

    # 4 Check Stock
    elif choice == "4":
        for data in products.values():
            print(data["name"], "| Stock:", data["quantity"])
            if data["quantity"] < 5:
                print("⚠ Low Stock!")

    # 5 Selling List
    elif choice == "5":
        if sold_items:
            print("\n===== SOLD ITEMS =====")
            for data in sold_items.values():
                print(data["name"], "| Sold:", data["quantity"])
        else:
            print("No items sold yet.")

    # 6 Sales Report
    elif choice == "6":
        total_revenue = 0
        print("\n===== SALES REPORT =====")
        for sale in sales:
            print(sale["bill_no"], "|", sale["date"], "|", round(sale["amount"],2))
            total_revenue += sale["amount"]
        print("Total Revenue:", round(total_revenue,2))

    # 7 Search
    elif choice == "7":
        name = input("Enter product name: ").lower()
        for pid, data in products.items():
            if name in data["name"].lower():
                print(pid, data)

    # 8 Update Price
    elif choice == "8":
        pid = input("Enter Product ID: ")
        if pid in products:
            new_price = float(input("Enter New Price: "))
            products[pid]["price"] = new_price
            save_all()
            print("Price Updated.")
        else:
            print("Product not found.")

    # 9 Delete Product
    elif choice == "9":
        pid = input("Enter Product ID: ")
        if pid in products:
            del products[pid]
            save_all()
            print("Product Deleted.")
        else:
            print("Product not found.")

    # 10 Exit
    elif choice == "10":
        save_all()
        print("Data Saved Successfully!")
        print("Thank You for using Stationery Shop System")
        break

    else:
        print("Invalid Choice!")
