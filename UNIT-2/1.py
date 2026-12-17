'''Split the program into a custom helper module ( billing_utils.py ) and a main driver script importing both 
your module and standard libraries ( math , datetime ). Maintain store inventory in nested dictionaries
( code: {name, price, stock} ), manage cart items in a list, use set operations to track unique purchased
categories and compare against promotional items, apply tiered discounts/GST, and print a timestamped 
invoice.'''


# MINI STORE BILLING AND INVENTORY MANAGEMENT SYSTEM

import math
import datetime


# 1. Store Inventory using Nested Dictionary

inventory = {
    "P101": {
        "name": "Laptop",
        "price": 45000,
        "stock": 5,
        "category": "Electronics"
    },

    "P102": {
        "name": "Mouse",
        "price": 500,
        "stock": 20,
        "category": "Electronics"
    },

    "P103": {
        "name": "Notebook",
        "price": 100,
        "stock": 50,
        "category": "Stationery"
    },

    "P104": {
        "name": "Pen",
        "price": 20,
        "stock": 100,
        "category": "Stationery"
    },

    "P105": {
        "name": "Bag",
        "price": 1200,
        "stock": 10,
        "category": "Accessories"
    }
}


# 2. Shopping Cart

cart = []

# Promotional Categories
promotional_categories = {
    "Electronics",
    "Accessories",
    "Clothing"
}


# 3. Display Inventory

def display_inventory():

    print("\n========== STORE INVENTORY ==========")
    print("Code\tName\t\tPrice\tStock")

    for code, item in inventory.items():
        print(code, "\t", item["name"], "\t",
              item["price"], "\t", item["stock"])


# 4. Add Product to Cart

def add_to_cart():

    display_inventory()

    code = input("\nEnter Product Code: ").upper()

    if code not in inventory:
        print("Invalid Product Code!")
        return

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("Quantity must be positive!")
            return

        if quantity > inventory[code]["stock"]:
            print("Insufficient Stock!")
            return

        inventory[code]["stock"] -= quantity

        cart.append({
            "code": code,
            "name": inventory[code]["name"],
            "price": inventory[code]["price"],
            "quantity": quantity,
            "category": inventory[code]["category"]
        })

        print("Product added to cart successfully!")

    except ValueError:
        print("Please enter a valid quantity!")


# 5. View Cart

def view_cart():

    print("\n========== SHOPPING CART ==========")

    if len(cart) == 0:
        print("Cart is empty!")
        return

    for item in cart:
        amount = item["price"] * item["quantity"]

        print(item["name"], "x", item["quantity"],
              "= Rs.", amount)

    subtotal = calculate_subtotal()
    print("Cart Subtotal: Rs.", subtotal)


# 6. Calculate Subtotal

def calculate_subtotal():

    subtotal = 0

    for item in cart:
        subtotal += item["price"] * item["quantity"]

    return subtotal


# 7. Calculate Tiered Discount

def calculate_discount(subtotal):

    if subtotal >= 5000:
        rate = 0.20

    elif subtotal >= 3000:
        rate = 0.15

    elif subtotal >= 1000:
        rate = 0.10

    else:
        rate = 0

    discount = subtotal * rate

    return discount


# 8. Calculate GST

def calculate_gst(amount):

    gst_rate = 0.18

    return amount * gst_rate


# 9. Unique Purchased Categories using Set

def get_categories():

    categories = set()

    for item in cart:
        categories.add(item["category"])

    return categories


# 10. Compare Promotional Categories

def check_promotions(categories):

    eligible = categories.intersection(
        promotional_categories
    )

    remaining = promotional_categories.difference(
        categories
    )

    return eligible, remaining


# 11. Generate Invoice

def generate_invoice():

    if len(cart) == 0:
        print("Cart is empty! Add products first.")
        return

    subtotal = calculate_subtotal()

    discount = calculate_discount(subtotal)

    taxable_amount = subtotal - discount

    gst = calculate_gst(taxable_amount)

    total = taxable_amount + gst

    categories = get_categories()

    eligible, remaining = check_promotions(categories)

    # Current Date and Time
    now = datetime.datetime.now()

    print("\n\n========== STORE INVOICE ==========")

    print("Date:", now.strftime("%d-%m-%Y"))
    print("Time:", now.strftime("%H:%M:%S"))

    print("-----------------------------------")

    print("Product\t\tQty\tAmount")

    for item in cart:

        amount = item["price"] * item["quantity"]

        print(item["name"], "\t",
              item["quantity"], "\t", amount)

    print("-----------------------------------")

    print("Subtotal       : Rs.", round(subtotal, 2))
    print("Discount       : Rs.", round(discount, 2))
    print("GST (18%)      : Rs.", round(gst, 2))

    print("-----------------------------------")

    print("Final Amount   : Rs.", math.ceil(total))

    print("-----------------------------------")

    print("Purchased Categories:", categories)

    print("Eligible Promotions:", eligible)

    print("Remaining Promotional Categories:", remaining)

    print("===================================")
    print("Thank You for Shopping!")

    # Clear cart after billing
    cart.clear()


# 12. Main Menu

print("\n===== WELCOME TO MINI STORE =====")

while True:

    print("\n1. Display Inventory")
    print("2. Add Product to Cart")
    print("3. View Cart")
    print("4. Generate Invoice")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        display_inventory()

    elif choice == "2":

        add_to_cart()

    elif choice == "3":

        view_cart()

    elif choice == "4":

        generate_invoice()

    elif choice == "5":

        print("Thank you! Visit Again.")
        break

    else:

        print("Invalid Choice! Please try again.")
        continue
