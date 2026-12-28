import pymysql
from decimal import Decimal

def connect():
    return pymysql.connect(
        host="gateway01.ap-northeast-1.prod.aws.tidbcloud.com",
        user="3ZaeRdPS6BGG8xz.root",
        password="YdQGZlhwljc4QSnY",
        database="price_monitor",
        port=4000,
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )

def setup_tables():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS products (
        id INT PRIMARY KEY,
        title VARCHAR(255) NOT NULL,
        category VARCHAR(100))""")
    cur.execute("""CREATE TABLE IF NOT EXISTS price_history (
        id INT AUTO_INCREMENT PRIMARY KEY,
        product_id INT NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        checked_at DATETIME NOT NULL,
        FOREIGN KEY (product_id) REFERENCES products(id))""")
    cur.execute("""CREATE TABLE IF NOT EXISTS alerts (
        id INT AUTO_INCREMENT PRIMARY KEY,
        product_id INT NOT NULL,
        old_price DECIMAL(10,2),
        new_price DECIMAL(10,2),
        change_pct DECIMAL(6,2),
        created_at DATETIME NOT NULL,
        FOREIGN KEY (product_id) REFERENCES products(id))""")
    cur.close()
    conn.close()

def run_query(sql, params=()):
    conn = connect()
    cur = conn.cursor()
    cur.execute(sql, params)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    for row in rows:
        for k in row:
            if isinstance(row[k], Decimal):
                row[k] = float(row[k])
    return rows

def delete_all_data():
    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM alerts")
    cur.execute("DELETE FROM price_history")
    cur.execute("DELETE FROM products")
    cur.close()
    conn.close()