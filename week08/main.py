
from cafe import Order
from storage import (
    load_menu,
    save_menu,
    append_order,
    load_orders,
    write_report
)


def main():
    try:
        menu = load_menu()
    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return

    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = input(
            "\nmenu / order / history / report / quit: "
        ).strip().lower()

        if command == "menu":
            for item in menu.values():
                print(item)

        elif command == "order":
            customer = input("Customer name: ").strip()

            if not customer:
                print("Customer name cannot be empty.")
                continue

            orders = load_orders()
            order_id = len(orders) + 1
            order = Order(order_id, customer)

            while True:
                code = input(
                    "Item code (or done): "
                ).strip().upper()

                if code == "DONE":
                    break

                if code not in menu:
                    print("Unknown code.")
                    continue

                item = menu[code]

                try:
                    quantity = int(input("Quantity: "))
                except ValueError:
                    print("Enter a whole number.")
                    continue

                if quantity < 1:
                    print("Quantity must be at least 1.")
                    continue

                if not item.can_sell(quantity):
                    print(f"Not enough stock. Available: {item.stock}")
                    continue

                order.add(item, quantity)
                print(f"Added: {quantity} x {item.name}")

            if not order.lines:
                print("Order cancelled (no items).")
            else:
                print(order.receipt())
                append_order(order)
                save_menu(menu)

        elif command == "history":
            orders = load_orders()

            if not orders:
                print("No orders yet.")
            else:
                for order_id, customer, items, total in orders:
                    item_count = sum(items.values())

                    print(
                        f"{order_id} | {customer} | "
                        f"{item_count} items | {total:.2f} TRY"
                    )

        elif command == "report":
            orders = load_orders()

            number_of_orders = len(orders)
            revenue = sum(order[3] for order in orders)

            if number_of_orders > 0:
                average = revenue / number_of_orders
            else:
                average = 0

            sold_items = {}
            category_sales = {}

            for order_id, customer, items, total in orders:
                for code, quantity in items.items():
                    sold_items[code] = (
                        sold_items.get(code, 0) + quantity
                    )

                    if code in menu:
                        category = menu[code].category

                        category_sales[category] = (
                            category_sales.get(category, 0) + quantity
                        )

            if sold_items:
                best_code = max(sold_items, key=sold_items.get)

                if best_code in menu:
                    best_seller = (
                        f"{menu[best_code].name} "
                        f"({sold_items[best_code]})"
                    )
                else:
                    best_seller = (
                        f"{best_code} ({sold_items[best_code]})"
                    )
            else:
                best_seller = "none"

            low_stock = [
                f"{item.name} ({item.stock})"
                for item in menu.values()
                if item.stock < 5
            ]

            if low_stock:
                low_stock_text = ", ".join(low_stock)
            else:
                low_stock_text = "none"

            report_lines = [
                f"Orders: {number_of_orders}",
                f"Revenue: {revenue:.2f} TRY",
                f"Average order: {average:.2f} TRY",
                f"Best seller: {best_seller}",
                "Items sold by category:"
            ]

            for category in ("coffee", "tea", "food"):
                report_lines.append(
                    f"  {category}: {category_sales.get(category, 0)}"
                )

            report_lines.append(f"Low stock: {low_stock_text}")

            for line in report_lines:
                print(line)

            write_report(report_lines)
            print("Report saved to data/report.txt")

        elif command == "quit":
            print("Goodbye.")
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
