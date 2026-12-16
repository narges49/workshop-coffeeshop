
menu = {
    "coffee": 80000,
    "tea": 50000,
    "cake": 120000
}

def show_menu():
    
    for item in menu:
        print(item, ":", menu[item], "T")
    print("------------")