import sqlite3

conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

def setup_db():
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS suppliers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            phone TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS stock (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            supplier_id INTEGER,
            quantity INTEGER NOT NULL,
            reorder_level INTEGER NOT NULL,
            FOREIGN KEY (supplier_id) REFERENCES suppliers(id)
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS purchase_orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            stock_id INTEGER,
            order_date TEXT,
            quantity_ordered INTEGER,
            FOREIGN KEY (stock_id) REFERENCES stock(id)
        )
    ''')
    conn.commit()

def add_supplier(name, email, phone):
    cursor.execute('INSERT INTO suppliers (name, email, phone) VALUES (?, ?, ?)', (name, email, phone))
    conn.commit()

def add_stock(item_name, supplier_id, quantity, reorder_level):
    cursor.execute('INSERT INTO stock (item_name, supplier_id, quantity, reorder_level) VALUES (?, ?, ?, ?)',
                   (item_name, supplier_id, quantity, reorder_level))
    conn.commit()

def add_purchase_order(stock_id, order_date, quantity_ordered):
    cursor.execute('INSERT INTO purchase_orders (stock_id, order_date, quantity_ordered) VALUES (?, ?, ?)',
                   (stock_id, order_date, quantity_ordered))
    conn.commit()

def get_low_stock_items():
    cursor.execute('SELECT item_name, quantity, reorder_level FROM stock WHERE quantity <= reorder_level')
    return cursor.fetchall()

def get_all_stock():
    cursor.execute('''
        SELECT stock.id, stock.item_name, suppliers.name, stock.quantity, stock.reorder_level
        FROM stock LEFT JOIN suppliers ON stock.supplier_id = suppliers.id
    ''')
    return cursor.fetchall()

def get_all_suppliers():
    cursor.execute('SELECT * FROM suppliers')
    return cursor.fetchall()

def get_all_purchase_orders():
    cursor.execute('''
        SELECT purchase_orders.id, stock.item_name, purchase_orders.order_date, purchase_orders.quantity_ordered
        FROM purchase_orders LEFT JOIN stock ON purchase_orders.stock_id = stock.id
    ''')
    return cursor.fetchall()
