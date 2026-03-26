cart = []

# Add Product
def add_item():
    name = input("Product name: ")
    price = float(input("Price: "))
    qty = int(input("Quantity: "))

    cart.append({"name": name, "price": price, "qty": qty})
    print("Item added!\n")


# Display Cart
def show_cart():
    total = 0
    print("\nCart Items:")
    
    for item in cart:
        amount = item["price"] * item["qty"]
        total += amount
        print(f"{item['name']} - {item['price']} x {item['qty']} = {amount}")
    
    print("Total Bill:", total)
    print()


# Remove Item
def remove_item():
    show_cart()
    name = input("Enter product name to remove: ")

    for item in cart:
        if item["name"] == name:
            cart.remove(item)
            print("Item removed!\n")
            return
    
    print("Item not found!\n")


# Menu
while True:
    print("1.Add  2.Show  3.Remove  4.Exit")
    ch = input("Choice: ")

    if ch == "1":
        add_item()
    elif ch == "2":
        show_cart()
    elif ch == "3":
        remove_item()
    elif ch == "4":
        break
    else:
        print("Wrong choice\n")