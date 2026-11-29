import sqlite3


def connect():
    return sqlite3.connect("inventory.db")


def insert(name, code, category, purchase_price,
           sale_price, quantity, min_quantity):

    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO products
        VALUES (NULL, ?, ?, ?, ?, ?, ?, ?)
    """, (name, code, category, purchase_price,
          sale_price, quantity, min_quantity))

    conn.commit()
    conn.close()


def view():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM products")
    rows = cur.fetchall()

    conn.close()
    return rows


def search(name=""):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM products WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    rows = cur.fetchall()
    conn.close()
    return rows


def update(product_id, name, code, category,
           purchase_price, sale_price, quantity, min_quantity):

    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        UPDATE products
        SET name=?, code=?, category=?,
            purchase_price=?, sale_price=?,
            quantity=?, min_quantity=?
        WHERE id=?
    """, (name, code, category, purchase_price,
          sale_price, quantity, min_quantity, product_id))

    conn.commit()
    conn.close()


def delete(product_id):
    conn = connect()
    cur = conn.cursor()

    cur.execute("DELETE FROM products WHERE id=?", (product_id,))

    conn.commit()
    conn.close()