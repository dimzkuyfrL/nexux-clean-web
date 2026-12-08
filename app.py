import os

from flask import Flask, render_template, request, jsonify
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "db_nexus_clean"),
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

# === HALAMAN WEB ===
@app.route("/")
def index():
    return render_template("nexus.html")

@app.route("/admin")
def admin():
    return render_template("nexus_admin.html")

# === API: AMBIL SEMUA PESANAN & PELANGGAN (UNTUK ADMIN) ===
@app.route("/api/orders", methods=["GET"])
def get_orders():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, name, phone, service, material, status, order_date AS date, price, notes FROM orders ORDER BY created_at DESC")
    orders = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(orders)

@app.route("/api/customers", methods=["GET"])
def get_customers():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, name, phone, total_orders AS totalOrders, total_spent AS totalSpent FROM customers ORDER BY id DESC")
    customers = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(customers)

# === API: SIMPAN PESANAN BARU DARI PELANGGAN / ADMIN ===
@app.route("/api/orders", methods=["POST"])
def create_order():
    data = request.json
    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    # 1. Simpan ke tabel orders
    sql_order = """
        INSERT INTO orders (id, name, phone, service, material, status, order_date, price, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql_order, (
        data["id"],
        data["name"],
        data["phone"],
        data["service"],
        data["material"],
        data.get("status", "Diproses"),
        data["date"],
        int(data["price"]),
        data.get("notes", "")
    ))

    # 2. Otomatis simpan / perbarui rekap di tabel customers berdasarkan nomor WA
    qty = int(data.get("qty", 1))
    price = int(data["price"])
    cursor.execute("SELECT * FROM customers WHERE phone = %s", (data["phone"],))
    existing_cust = cursor.fetchone()

    if existing_cust:
        cursor.execute(
            "UPDATE customers SET name = %s, total_orders = total_orders + %s, total_spent = total_spent + %s WHERE phone = %s",
            (data["name"], qty, price, data["phone"])
        )
    else:
        cursor.execute(
            "INSERT INTO customers (name, phone, total_orders, total_spent) VALUES (%s, %s, %s, %s)",
            (data["name"], data["phone"], qty, price)
        )

    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Pesanan dan data pelanggan berhasil tersimpan ke database!", "id": data["id"]}), 201

# === API: UPDATE STATUS PESANAN DARI DASHBOARD ADMIN ===
@app.route("/api/orders/<order_id>/status", methods=["PUT"])
def update_order_status(order_id):
    data = request.json
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE orders SET status = %s WHERE id = %s", (data["status"], order_id))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Status diperbarui"})

# === API: HAPUS PESANAN DARI DASHBOARD ADMIN ===
@app.route("/api/orders/<order_id>", methods=["DELETE"])
def delete_order(order_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM orders WHERE id = %s", (order_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Pesanan dihapus"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
