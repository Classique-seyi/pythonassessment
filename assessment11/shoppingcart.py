import sys
cart = []

def collect_inputs():
    while True:
        name = input("What would you like to add to cart today?\n").strip().capitalize()
        if not name:
            print("Name can't be empty")
        break
    while True:
        try:
            price = float(input("What is the cost of the item you're adding?\n"))

            if price <= 0:
                print("Price should be above 0 ideally")
                continue
        except ValueError:
            print("Please input a valid price")
            continue
        break
    while True:
        try:
            qty = int(input(f"How many {name} are you getting?\n"))
            if qty <= 0:
                print("Quantity can't be less than 1")
        except ValueError:
            print("Please input a valid price")
            continue
        break
    return name, price, qty

def add_item(cart, name, price, qty):
   
    item = {
        "name": name,
        "price": price,
        "quantity": qty
    }
    cart.append(item)
    print("Item added successfully to cart")

def remove_item(cart, name):
    if not 
    pass

def cart_total(cart):
    pass

def apply_discount(total, percent):
    pass

def main():
    while True:
        print("=" * 66)
        print("SHOPPING MENU".center(66))
        print("=" * 66)
        print('''
1. Add item
2. Remove item
3. Total of items
4. Apply discount
5. Exit
''')
        choice = input("What would you like to do today?\n").strip()
        if not choice:
            print("Choice can't be empty")

        if choice == "1":
            name, price, qty = collect_inputs()
            add_item(cart, name, price, qty)
        elif choice == "2":
            remove_item()
        elif choice == "3":
            cart_total()
        elif choice == "4":
            apply_discount()
        elif choice == "5":
            sys.exit(0)
        else:
            print("Please enter a valid option from 1-5")



main()