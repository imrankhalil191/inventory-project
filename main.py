import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price REAL,
    quantity INTEGER
)
""")

conn.commit()

# ---------------- FUNCTIONS ----------------

def add_item():
    name = input("Item name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    cursor.execute(
        "INSERT INTO items (name, price, quantity) VALUES (?, ?, ?)",
        (name, price, quantity)
    )
    conn.commit()
    print("Item added")


def view_items():
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()

    if not items:
        print("No items")
        return

    print("\n--- INVENTORY ---")
    for item in items:
        print(f"{item[0]} | {item[1]} | ${item[2]} | Qty: {item[3]}")


def update_item():
    item_id = int(input("ID to update: "))
    price = float(input("New price: "))
    qty = int(input("New qty: "))

    cursor.execute("""
    UPDATE items
    SET price = ?, quantity = ?
    WHERE id = ?
    """, (price, qty, item_id))

    conn.commit()
    print("Updated")


def delete_item():
    item_id = int(input("ID to delete: "))

    cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
    conn.commit()

    print("Deleted")


# ---------------- MENU ----------------

def menu():
    while True:
        print("\n1. Add Item")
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
            break
        else:
            print("Invalid")

menu()
conn.close()
