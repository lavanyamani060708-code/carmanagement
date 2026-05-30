import sqlite3

def connect():
    conn = sqlite3.connect("car_rental.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cars (
        car_id INTEGER PRIMARY KEY AUTOINCREMENT,
        car_name TEXT NOT NULL,
        car_model TEXT NOT NULL,
        price_per_day INTEGER NOT NULL,
        status TEXT DEFAULT 'Available'
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT NOT NULL,
        phone TEXT NOT NULL,
        rented_car TEXT
    )
    """)

    conn.commit()
    conn.close()

def add_car(car_name, car_model, price_per_day):
    conn = sqlite3.connect("car_rental.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO cars (car_name, car_model, price_per_day) VALUES (?, ?, ?)",
                   (car_name, car_model, price_per_day))
    conn.commit()
    conn.close()

def view_cars():
    conn = sqlite3.connect("car_rental.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cars")
    cars = cursor.fetchall()
    conn.close()
    return cars

def rent_car(customer_name, phone, car_id):
    conn = sqlite3.connect("car_rental.db")
    cursor = conn.cursor()

    cursor.execute("SELECT car_name, status FROM cars WHERE car_id = ?", (car_id,))
    car = cursor.fetchone()

    if car and car[1] == "Available":
        cursor.execute("UPDATE cars SET status = 'Rented' WHERE car_id = ?", (car_id,))
        cursor.execute("INSERT INTO customers (customer_name, phone, rented_car) VALUES (?, ?, ?)",
                       (customer_name, phone, car[0]))
        conn.commit()
        conn.close()
        return True
    else:
        conn.close()
        return False

def return_car(car_id):
    conn = sqlite3.connect("car_rental.db")
    cursor = conn.cursor()

    cursor.execute("SELECT car_name FROM cars WHERE car_id = ?", (car_id,))
    car = cursor.fetchone()

    if car:
        cursor.execute("UPDATE cars SET status = 'Available' WHERE car_id = ?", (car_id,))
        cursor.execute("UPDATE customers SET rented_car = NULL WHERE rented_car = ?", (car[0],))
        conn.commit()
        conn.close()
        return True
    else:
        conn.close()
        return False

def view_customers():
    conn = sqlite3.connect("car_rental.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers")
    customers = cursor.fetchall()
    conn.close()
    return customers