
from flask import Flask, render_template_string, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "practice-ecommerce-secret-key"

products = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Smartphone", "price": 25000},
    {"id": 3, "name": "Headphones", "price": 2000},
    {"id": 4, "name": "Smart Watch", "price": 5000},
    {"id": 5, "name": "Keyboard", "price": 1500}
]

HOME_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Python E-Commerce Store</title>
    <style>
        body { font-family: Arial; margin: 40px; background: #f4f4f4; }
        h1 { color: #222; }
        .product {
            background: white; padding: 20px; margin: 15px;
            display: inline-block; width: 200px; border-radius: 8px;
        }
        button {
            background: #007bff; color: white; padding: 10px;
            border: none; cursor: pointer;
        }
        a { text-decoration: none; }
    </style>
</head>
<body>
    <h1>Welcome to Python E-Commerce Store</h1>
    <a href="/cart">View Cart ({{ cart_count }})</a>
    <hr>
    {% for product in products %}
    <div class="product">
        <h3>{{ product.name }}</h3>
        <p>Price: Rs. {{ product.price }}</p>
        <form action="/add/{{ product.id }}" method="post">
            <button type="submit">Add to Cart</button>
        </form>
    </div>
    {% endfor %}
</body>
</html>
"""

CART_PAGE = """
<h1>Shopping Cart</h1>
{% if cart %}
    {% for item in cart %}
        <p>{{ item.name }} - Rs. {{ item.price }}</p>
    {% endfor %}
    <h3>Total: Rs. {{ total }}</h3>
    <a href="/checkout">Place Order</a>
{% else %}
    <p>Your cart is empty.</p>
{% endif %}
<br><br>
<a href="/">Continue Shopping</a>
"""

SUCCESS_PAGE = """
<h1>Order Placed Successfully!</h1>
<p>Thank you for shopping with us.</p>
<a href="/">Continue Shopping</a>
"""

@app.route("/")
def home():
    cart_count = sum(session.get("cart", {}).values())
    return render_template_string(
        HOME_PAGE, products=products, cart_count=cart_count
    )

@app.route("/add/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    product = next(
        (p for p in products if p["id"] == product_id), None
    )

    if product is None:
        return "Product not found", 404

    cart = session.get("cart", {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    session["cart"] = cart

    return redirect(url_for("home"))

@app.route("/cart")
def view_cart():
    cart_data = session.get("cart", {})
    cart_items = []
    total = 0

    for product in products:
        quantity = cart_data.get(str(product["id"]), 0)

        if quantity:
            item = product.copy()
            item["quantity"] = quantity
            item["price"] = product["price"] * quantity
            cart_items.append(item)
            total += item["price"]

    return render_template_string(
        CART_PAGE, cart=cart_items, total=total
    )

@app.route("/checkout")
def checkout():
    cart = session.get("cart", {})

    if not cart:
        return redirect(url_for("view_cart"))

    session["cart"] = {}

    return render_template_string(SUCCESS_PAGE)

@app.route("/health")
def health():
    return {"status": "UP", "application": "Ecommerce App"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
