from flask import Flask, request, redirect
import sqlite3

app = Flask(__name__)

def database():
    return sqlite3.connect("food.db")

with database() as db:
    db.execute("""CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer TEXT,
        food TEXT,
        price INTEGER,
        status TEXT)""")

menu = {"Pizza": 200, "Burger": 100, "Biryani": 150}

@app.route("/")
def home():
    return """
    <h1>Online Food Ordering System</h1>
    <h3>Restaurant: Food Corner</h3>
    <form action="/order" method="post">
        Customer Name:
        <input name="customer" required><br><br>
        Select Food:
        <select name="food">
            <option>Pizza</option>
            <option>Burger</option>
            <option>Biryani</option>
        </select><br><br>
        <button>Place Order</button>
    </form>
    <br><a href="/orders">View Orders</a>
    """

@app.route("/order", methods=["POST"])
def order():
    customer = request.form["customer"]
    food = request.form["food"]
    if food not in menu:
        return "Invalid food item", 400
    with database() as db:
        db.execute(
            "INSERT INTO orders(customer,food,price,status) VALUES(?,?,?,?)",
            (customer, food, menu[food], "Order Received"))
    return redirect("/orders")

@app.route("/orders")
def orders():
    with database() as db:
        data = db.execute("SELECT * FROM orders").fetchall()

    return {
        "orders": [
            {"id": r[0], "customer": r[1], "food": r[2],
             "price": r[3], "status": r[4]}
            for r in data
        ]
    }

if __name__ == "__main__":
    app.run()