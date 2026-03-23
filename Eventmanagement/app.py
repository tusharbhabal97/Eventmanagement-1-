import os
from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from mysql.connector import Error
from admin_panel import admin_bp
from db import get_connection

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "supersecretkey")
app.register_blueprint(admin_bp)


def get_db_connection():
    return get_connection()


def ensure_booking_food_table(cursor):
    # Keeps old databases working even if booking_food is missing.
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS booking_food (
            id INT AUTO_INCREMENT PRIMARY KEY,
            booking_id INT NOT NULL,
            food_id INT NOT NULL,
            quantity INT NOT NULL,
            subtotal DECIMAL(10,2) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (booking_id) REFERENCES bookings(id) ON DELETE CASCADE,
            FOREIGN KEY (food_id) REFERENCES food_items(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    )


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about_us")
def about_us():
    return render_template("about_us.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        fullname = request.form["fullname"].strip()
        number = request.form["number"].strip()
        email = request.form["email"].strip()
        password = request.form["password"]
        address = request.form["address"].strip()

        con = None
        cursor = None
        try:
            con = get_db_connection()
            cursor = con.cursor(dictionary=True)

            cursor.execute("SELECT id FROM users WHERE email=%s", (email,))
            existing_user = cursor.fetchone()
            if existing_user:
                return "Email already registered. Please login."

            cursor.execute(
                "INSERT INTO users (fullname, number, email, password, address) VALUES (%s,%s,%s,%s,%s)",
                (fullname, number, email, password, address),
            )
            con.commit()
            return redirect(url_for("login"))
        except Error as exc:
            return f"Registration failed: {exc}"
        finally:
            if cursor:
                cursor.close()
            if con:
                con.close()

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        con = None
        cursor = None
        try:
            con = get_db_connection()
            cursor = con.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM users WHERE fullname=%s AND password=%s",
                (username, password),
            )
            user = cursor.fetchone()
        except Error as exc:
            return f"Login failed: {exc}"
        finally:
            if cursor:
                cursor.close()
            if con:
                con.close()

        if user:
            session["user"] = user["id"]
            session["username"] = user["fullname"]
            return redirect(url_for("select_event"))
        return "Invalid login details"

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/book_event")
def book_event_redirect():
    return redirect(url_for("select_event"))


@app.route("/select_event", methods=["GET", "POST"])
def select_event():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        event_name = request.form.get("event_name", "").strip()
        if not event_name:
            return "Please select an event"

        con = None
        cursor = None
        try:
            con = get_db_connection()
            cursor = con.cursor()
            cursor.execute(
                "INSERT INTO bookings (user_id, event_name) VALUES (%s,%s)",
                (session["user"], event_name),
            )
            con.commit()
            booking_id = cursor.lastrowid
            session["current_booking_id"] = booking_id
            session["event_name"] = event_name
            return redirect(url_for("food", booking_id=booking_id))
        except Error as exc:
            return f"Could not create booking: {exc}"
        finally:
            if cursor:
                cursor.close()
            if con:
                con.close()

    return render_template("select_event.html")


@app.route("/food", methods=["GET", "POST"])
def food():
    if "user" not in session:
        return redirect(url_for("login"))

    con = None
    cursor = None
    try:
        con = get_db_connection()
        cursor = con.cursor(dictionary=True)

        if request.method == "POST":
            booking_id = request.form.get("booking_id")
            if not booking_id:
                return "Missing booking id"

            food_ids = request.form.getlist("food_id[]")
            quantities = request.form.getlist("quantity[]")

            ensure_booking_food_table(cursor)

            inserted_rows = 0
            for fid, qty in zip(food_ids, quantities):
                qty_int = int(qty) if qty else 0
                if qty_int <= 0:
                    continue

                cursor.execute("SELECT price FROM food_items WHERE id=%s", (fid,))
                row = cursor.fetchone()
                if not row:
                    continue

                subtotal = float(row["price"]) * qty_int
                cursor.execute(
                    "INSERT INTO booking_food (booking_id, food_id, quantity, subtotal) VALUES (%s,%s,%s,%s)",
                    (booking_id, fid, qty_int, subtotal),
                )
                inserted_rows += 1

            con.commit()
            if inserted_rows == 0:
                return "No food items selected"
            session["current_booking_id"] = int(booking_id)
            return redirect(url_for("venue_page", booking_id=booking_id))

        booking_id = request.args.get("booking_id") or session.get("current_booking_id")
        if not booking_id:
            return redirect(url_for("select_event"))
        cursor.execute("SELECT * FROM food_items ORDER BY category ASC, name ASC")
        foods = cursor.fetchall()
        return render_template("food.html", foods=foods, booking_id=booking_id)
    except Error as exc:
        return f"Food selection failed: {exc}"
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


@app.route("/my_bookings")
def my_bookings():
    if "user" not in session:
        return redirect(url_for("login"))

    con = None
    cursor = None
    try:
        con = get_db_connection()
        cursor = con.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, event_name, booking_date FROM bookings WHERE user_id=%s ORDER BY id DESC",
            (session["user"],),
        )
        bookings = cursor.fetchall()
        return render_template("my_bookings.html", bookings=bookings)
    except Error as exc:
        return f"Could not fetch bookings: {exc}"
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


@app.route("/venue")
def venue_page():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("venu.html")


@app.route("/decoration")
def decoration_page():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("decoration.html")


@app.route("/booking", methods=["GET", "POST"])
def booking_page():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("booking.html")


@app.route("/update_booking")
def update_booking():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("update_booking.html")


@app.route("/payment", methods=["GET", "POST"])
def payment_page():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("payment.html")


@app.route("/payment_pay")
def payment_pay():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("payment_pay.html")


@app.route("/demo_pdf")
def demo_pdf():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("demo_pdf.html")


@app.route("/forget_password")
def forget_password():
    return render_template("forget_password.html")


@app.route("/success")
def success_page():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("success.html")


@app.route("/api/get_food_items")
def get_food_items_api():
    con = None
    cursor = None
    try:
        con = get_db_connection()
        cursor = con.cursor(dictionary=True)
        cursor.execute("SELECT id, name, category, price FROM food_items ORDER BY category, name")
        return jsonify(cursor.fetchall())
    except Error as exc:
        return jsonify({"error": str(exc)}), 500
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


if __name__ == "__main__":
    app.run(debug=True)
