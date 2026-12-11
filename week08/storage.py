from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}

    with MENU_FILE.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue

            parts = line.split("|")

            if len(parts) != 5:
                print(f"Skipped line {line_number}: {line}")
                continue

            code, name, category, price, stock = parts

            try:
                price = float(price)
                stock = int(stock)
            except ValueError:
                print(f"Skipped line {line_number}: {line}")
                continue

            code = code.strip().upper()
            category = category.strip().lower()

            if category not in CATEGORIES:
                print(f"Skipped line {line_number}: {line}")
                continue

            item = MenuItem(code, name.strip(), category, price, stock)
            menu[code] = item

    return menu


def save_menu(menu):
    with MENU_FILE.open("w", encoding="utf-8") as file:
        for item in menu.values():
            file.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(exist_ok=True)

    with ORDERS_FILE.open("a", encoding="utf-8") as file:
        items = ",".join(
            f"{code}:{quantity}"
            for code, name, quantity, line_total in order.lines
        )

        file.write(
            f"{order.order_id}|{order.customer}|{items}|{order.total():.2f}\n"
        )


def load_orders():
    orders = []

    if not ORDERS_FILE.exists():
        return orders

    with ORDERS_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            parts = line.split("|")

            if len(parts) != 4:
                continue

            order_id, customer, items_text, total_text = parts

            try:
                order_id = int(order_id)
                total = float(total_text)

                items = {}
                if items_text:
                    for pair in items_text.split(","):
                        code, quantity = pair.split(":")
                        items[code] = int(quantity)

            except ValueError:
                continue

            orders.append((order_id, customer, items, total))

    return orders


def write_report(lines):
    DATA.mkdir(exist_ok=True)

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        for line in lines:
            file.write(str(line) + "\n")
