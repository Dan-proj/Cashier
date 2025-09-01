#ITEMS AND PRICES IN A FAST FOOD RESTAURANT
menu = {
    "Donut": 25,
    "Fries": 50,
    "Burger": 75,
    "Coke": 20,
    "Pizza": 120
}

cart = {}  # to store ordered items

def show_menu():
    print("\n====== MENU ======")
    for idx, (item, price) in enumerate(menu.items(), start=1):
        print(f"{idx}. {item} - PHP {price}")
    print("==================")

def add_to_cart(choice, qty):
    item = list(menu.keys())[choice - 1]
    price = menu[item]
    if item in cart:
        cart[item]["qty"] += qty
        cart[item]["total"] += price * qty
    else:
        cart[item] = {"qty": qty, "total": price * qty}
    print(f"\nAdded {qty} x {item} to cart.")

def show_cart():
    print("\n====== CART ======")
    total = 0
    for item, details in cart.items():
        print(f"{item} x {details['qty']} = PHP {details['total']}")
        total += details['total']
    print("==================")
    print(f"TOTAL: PHP {total}")
    return total

# Main program
while True:
    show_menu()
    try:
        choice = int(input("Select item number (0 to checkout): "))
        if choice == 0:
            break
        if 1 <= choice <= len(menu):
            qty = int(input("Enter quantity: "))
            add_to_cart(choice, qty)
        else:
            print("Invalid choice. Try again.")
    except ValueError:
        print("Please enter a valid number.")

# Checkout
if cart:
    total = show_cart()
    try:
        payment = float(input("Enter payment: PHP "))
        if payment >= total:
            change = payment - total
            print(f"\nPayment successful! Change: PHP {change:.2f}")
            print("🧾 Thank you for your purchase!")
        else:
            print("\nNot enough money. Transaction cancelled.")
    except ValueError:
        print("Invalid payment entered.")
else:
    print("\nNo items purchased.")
