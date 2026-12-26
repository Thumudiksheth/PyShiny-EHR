
import sqlite3
import pandas as pd

def connect_db():
    return sqlite3.connect("database/pharmadata.db")


def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            medicine_id INTEGER PRIMARY KEY,
            medicine_name TEXT NOT NULL,
            category TEXT,
            quantity INTEGER,
            price REAL,
            expiry_date TEXT
        )
    """)

    connection.commit()
    connection.close()


def insert_medicines():
    medicines = pd.read_csv("data/medicines.csv")

    connection = connect_db()

    medicines.to_sql(
        "medicines",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()
    print("Medicine records inserted successfully!")


def display_medicines():
    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM medicines")

    records = cursor.fetchall()

    print("\n===== DATABASE MEDICINE RECORDS =====")

    for record in records:
        print(record)

    connection.close()


if __name__ == "__main__":
    create_table()
    insert_medicines()
    display_medicines()

def inventory_analysis():
    connection = connect_db()
    cursor = connection.cursor()

    # 1. Find medicines with low stock
    print("\n===== LOW STOCK MEDICINES =====")

    cursor.execute("""
        SELECT medicine_name, quantity
        FROM medicines
        WHERE quantity < 100
    """)

    for record in cursor.fetchall():
        print(record)

    # 2. Calculate total inventory value
    print("\n===== TOTAL INVENTORY VALUE =====")

    cursor.execute("""
        SELECT SUM(quantity * price)
        FROM medicines
    """)

    result = cursor.fetchone()
    print("Total inventory value: Rs.", result[0])

    # 3. Find medicines by category
    print("\n===== MEDICINE CATEGORY SUMMARY =====")

    cursor.execute("""
        SELECT category, COUNT(*)
        FROM medicines
        GROUP BY category
    """)

    for record in cursor.fetchall():
        print(record)

    connection.close()
