from Order import orders

def calculate_total():
    total = 0
    for o in orders:
        total = total + o["price"] * o["count"]
    return total

def calculate_discount(total):
    if total > 1000000:
        return total * 10 // 100
    return 0

def print_invoice():
    if len(orders) == 0:
        print("No orders to print.")
        return
    print("\n--- Invoice ---")
    for o in orders:
        print(o["name"], "x", o["count"])
    total = calculate_total()
    discount = calculate_discount(total)
    print("Total:", total)
    print("Discount:", discount)
    print("Final amount:", total - discount)
    
