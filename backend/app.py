from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect('database/products.db')

# Add Product
@app.route('/add', methods=['POST'])
def add_product():
    data = request.json
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO products VALUES (?, ?, ?, ?)",
                (data['id'], data['name'], data['quantity'], data['price']))
    conn.commit()
    conn.close()
    return "Product Added"

# View Products
@app.route('/view', methods=['GET'])
def view_products():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    data = cur.fetchall()
    conn.close()
    return jsonify(data)

# Search Product
@app.route('/search/<int:id>')
def search_product(id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE product_id=?", (id,))
    data = cur.fetchone()
    conn.close()
    return jsonify(data)

# Update Quantity
@app.route('/update/<int:id>', methods=['PUT'])
def update_product(id):
    data = request.json
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("UPDATE products SET quantity=? WHERE product_id=?",
                (data['quantity'], id))
    conn.commit()
    conn.close()
    return "Updated"

# Delete Product
@app.route('/delete/<int:id>', methods=['DELETE'])
def delete_product(id):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE product_id=?", (id,))
    conn.commit()
    conn.close()
    return "Deleted"

# Low Stock Alert
@app.route('/lowstock')
def low_stock():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE quantity < 5")
    data = cur.fetchall()
    conn.close()
    return jsonify(data)

app.run(debug=True)