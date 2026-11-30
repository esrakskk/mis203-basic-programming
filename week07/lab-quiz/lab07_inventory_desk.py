
products = {
    "P101": {"name": "Notebook", "price": 50, "stock": 10},
    "P102": {"name": "Pen", "price": 15, "stock": 20},
    "P103": {"name": "Pencil", "price": 10, "stock": 15}
}

while True:
    print("\n1. Show stock")
    print("2. Sell items")
    print("3. Restock items")
    print("4. Print report")
    print("5. Exit")

    choice = input("Choice: ")

    if choice == "1":
        for code, p in products.items():
            print(code, p["name"], p["price"], p["stock"])

    elif choice == "2":
        code = input("Product code: ")

        if code in products:
            amount = int(input("Quantity: "))

            if amount > 0 and amount <= products[code]["stock"]:
                products[code]["stock"] -= amount
                print("Sale completed.")
            else:
                print("Invalid quantity or insufficient stock.")
        else:
            print("Product not found.")

    elif choice == "3":
        code = input("Product code: ")

        if code in products:
            amount = int(input("Quantity: "))

            if amount > 0:
                products[code]["stock"] += amount
                print("Stock updated.")
            else:
                print("Invalid quantity.")
        else:
            print("Product not found.")

    elif choice == "4":
        total = 0

        for code, p in products.items():
            value = p["price"] * p["stock"]
            total += value
            print(code, p["name"], "Stock:", p["stock"],
                  "Value:", value)

        print("Total inventory value:", total)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
