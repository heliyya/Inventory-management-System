import sqlite3


def connect():
    conn = sqlite3.connect("inventory.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            code TEXT,
            category TEXT,
            purchase_price INTEGER,
            sale_price INTEGER,
            quantity INTEGER,
            min_quantity INTEGER
        )
    """)

    conn.commit()
    conn.close()


connect()