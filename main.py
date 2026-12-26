
import os
import sqlite3

from flask import Flask, render_template, request, redirect, url_for

# Find the main PharmaData project folder
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

# Configure Flask
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates")
)

DATABASE = os.path.join(BASE_DIR, "database", "pharmadata.db")


# Database connection
def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Dashboard
@app.route("/")
def home():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM medicines ORDER BY medicine_id")
    medicines = cursor.fetchall()

    total_medicines = len(medicines)

    total_stock = sum(
        medicine["quantity"] for medicine in medicines
    )

    low_stock = sum(
        1 for medicine in medicines
        if medicine["quantity"] < 100
    )

    inventory_value = sum(
        medicine["quantity"] * medicine["price"]
        for medicine in medicines
    )

    connection.close()

    return render_template(
        "index.html",
        medicines=medicines,
        total_medicines=total_medicines,
        total_stock=total_stock,
        low_stock=low_stock,
        inventory_value=inventory_value
    )


# Add medicine
@app.route("/add", methods=["POST"])
def add_medicine():

    medicine_name = request.form["medicine_name"].strip()
    category = request.form["category"].strip()
    quantity = int(request.form["quantity"])
    price = float(request.form["price"])
    expiry_date = request.form["expiry_date"]

    if not medicine_name or not category or quantity < 0 or price < 0:
        return "Invalid medicine details", 400

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO medicines
        (medicine_name, category, quantity, price, expiry_date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        medicine_name,
        category,
        quantity,
        price,
        expiry_date
    ))

    connection.commit()
    connection.close()

    return redirect(url_for("home"))


# Edit medicine
@app.route("/edit/<int:medicine_id>", methods=["GET", "POST"])
def edit_medicine(medicine_id):

    connection = get_connection()
    cursor = connection.cursor()

    if request.method == "POST":

        medicine_name = request.form["medicine_name"].strip()
        category = request.form["category"].strip()
        quantity = int(request.form["quantity"])
        price = float(request.form["price"])
        expiry_date = request.form["expiry_date"]

        if not medicine_name or not category or quantity < 0 or price < 0:
            connection.close()
            return "Invalid medicine details", 400

        cursor.execute("""
            UPDATE medicines
            SET medicine_name = ?,
                category = ?,
                quantity = ?,
                price = ?,
                expiry_date = ?
            WHERE medicine_id = ?
        """, (
            medicine_name,
            category,
            quantity,
            price,
            expiry_date,
            medicine_id
        ))

        connection.commit()
        connection.close()

        return redirect(url_for("home"))

    cursor.execute(
        "SELECT * FROM medicines WHERE medicine_id = ?",
        (medicine_id,)
    )

    medicine = cursor.fetchone()
    connection.close()

    if medicine is None:
        return "Medicine not found", 404

    return render_template("edit.html", medicine=medicine)


# Delete medicine
@app.route("/delete/<int:medicine_id>", methods=["POST"])
def delete_medicine(medicine_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM medicines WHERE medicine_id = ?",
        (medicine_id,)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("home"))


# Run application
if __name__ == "__main__":
    app.run(debug=True)
