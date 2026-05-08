import sqlite3

# ---------------- DATABASE ----------------
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price REAL,
    quantity INTEGER
)
""")

conn.commit()

# ---------------- OOP CLASSES ----------------

class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


class InventoryItem(Item):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)

# ---------------- FUNCTIONS ----------------

def add_item():
    try:
        name = input("Item name: ")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))

        item = InventoryItem(name, price, quantity)

        cursor.execute(
            "INSERT INTO items (name, price, quantity) VALUES (?, ?, ?)",
            (item.name, item.price, item.quantity)
        )

        conn.commit()
        print("Item added!")

    except:
        print("Invalid input")


def view_items():
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()

    if not items:
        print("No items found.")
        return

    print("\n--- INVENTORY ---")
    for item in items:
        print(f"ID:{item[0]} | {item[1]} | ${item[2]} | Qty:{item[3]}")


def update_item():
    try:
        item_id = int(input("ID to update: "))
        price = float(input("New price: "))
        quantity = int(input("New quantity: "))

        cursor.execute("""
        UPDATE items
        SET price = ?, quantity = ?
        WHERE id = ?
        """, (price, quantity, item_id))

        conn.commit()
        print("Updated!")

    except:
        print("Invalid input")


def delete_item():
    try:
        item_id = int(input("ID to delete: "))

        cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
        conn.commit()

        print("Deleted!")

    except:
        print("Invalid input")

# ---------------- MENU ----------------

def menu():
    while True:
        print("\n===== INVENTORY MENU =====")
        print("1. Add Item")
        print("2. View Items")
        print("3. Update Item")
        print("4. Delete Item")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_item()

        elif choice == "2":
            view_items()

        elif choice == "3":
            update_item()

        elif choice == "4":
            delete_item()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option")

# ---------------- RUN PROGRAM ----------------
menu()

conn.close()
