from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "ecommerce_secret_key"


# MySQL Connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="sameer@12",
        database="ecommerce"
    )


# Home Page
@app.route("/")
def home():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("index.html", products=products)


# Product Page
@app.route("/product/<int:product_id>")
def product(product_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM products WHERE id = %s",
        (product_id,)
    )

    product_data = cursor.fetchone()

    cursor.close()
    db.close()

    return render_template(
        "product.html",
        product=product_data
    )


# Add to Cart
@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):
    cart = session.get("cart", [])

    cart.append(product_id)

    session["cart"] = cart

    return redirect(url_for("cart"))


# Cart Page
@app.route("/cart")
def cart():
    cart_items = session.get("cart", [])

    products = []

    if cart_items:
        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        for product_id in cart_items:
            cursor.execute(
                "SELECT * FROM products WHERE id = %s",
                (product_id,)
            )

            product_data = cursor.fetchone()

            if product_data:
                products.append(product_data)

        cursor.close()
        db.close()

    return render_template(
        "cart.html",
        products=products
    )


# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )

        user = cursor.fetchone()

        cursor.close()
        db.close()

        if user:
            session["user"] = user["name"]
            return redirect(url_for("home"))

        return "Invalid Email or Password"

    return render_template("login.html")


# Checkout Page
@app.route("/checkout")
def checkout():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("checkout.html")


# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)