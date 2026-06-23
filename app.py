
from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

FOODS = [
    {
        "id": 1,
        "name": "burger",
        "category": "Burger",
        "price": 199,
        "image": "burger.jpg"
    },
    {
        "id": 2,
        "name": "cake",
        "category": "cake",
        "price": 299,
        "image": "cake.jpg"
    },
    {
        "id": 3,
        "name": "noodles",
        "category": "Chicken",
        "price": 279,
        "image": "noodles.jpg"
    },
    {
        "id": 4,
        "name": "milkshake",
        "category": "Drink",
        "price": 149,
        "image": "milkshake.jpg"
    },
    {
        "id":5,
        "name":"Biryani",
        "category":"Rice",
        "price":199,
        "image":"biryani.jpg"
    },
    {
        "id":6,
        "name":"Samosa",
        "category":"snacks",
        "price":49,
        "image":"samosa.jpg"
    },
     {
        "id":7,
        "name":"Oreoshake",
        "category":"Drinks",
        "price":89,
        "image":"oreoshake.jpg"
    },
     {
        "id":8,
        "name":"Sandwhich",
        "category":"snacks",
        "price":69,
        "image":"sandwhich.jpg"
    },
     {
        "id":9,
        "name":"Idli",
        "category":"Breakfast",
        "price":49,
        "image":"idli.jpg"
    }
]

def init_db():
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        food_name TEXT,
        quantity INTEGER,
        price INTEGER,
        order_date TEXT
    )
    """)
    con.commit()
    con.close()

@app.route("/")
def home():
    return render_template("index.html", foods=FOODS)

@app.route("/order", methods=["POST"])
def order():
    food_name = request.form["food_name"]
    quantity = int(request.form["quantity"])
    price = int(request.form["price"])

    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute(
        "INSERT INTO orders(food_name,quantity,price,order_date) VALUES(?,?,?,?)",
        (food_name, quantity, price, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    con.commit()
    con.close()
    return redirect("/orders")

@app.route("/orders")
def orders():
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    data = cur.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
    con.close()
    return render_template("orders.html", orders=data)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
