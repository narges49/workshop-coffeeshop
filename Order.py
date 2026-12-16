from Menu import menu

orders = []

def add_order():
    name = input("Enter product name: ")
    if name not in menu:
        print("Sorry!")
        return
    count = int(input("Enter quantity: "))
    orders.append({"name": name, "price": menu[name], "count": count})
    print("...done...")

def show_orders():
    if len(orders) == 0:
        print("No orders yet.")
        return
    print("\n--- Orders ---")
    for o in orders:
        print(o["name"], "| price:", o["price"], "| count:", o["count"])
    