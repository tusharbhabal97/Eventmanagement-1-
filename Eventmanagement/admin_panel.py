from flask import Blueprint, render_template, request, redirect, url_for, session
from mysql.connector import Error
from db import get_connection

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def get_db_connection():
    return get_connection()


@admin_bp.route('/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        con = None
        cursor = None
        try:
            con = get_db_connection()
            cursor = con.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM users WHERE email=%s AND password=%s AND role='admin'",
                (email, password)
            )
            admin = cursor.fetchone()
        except Error as exc:
            return f"Admin login failed: {exc}"
        finally:
            if cursor:
                cursor.close()
            if con:
                con.close()

        if admin:
            session['admin'] = admin['id']
            return redirect(url_for('admin.admin_dashboard'))
        return "Invalid Admin Login"

    return render_template("Admin/Admin_login.html")


@admin_bp.route('/dashboard')
def admin_dashboard():
    if 'admin' not in session:
        return redirect(url_for('admin.admin_login'))

    con = None
    cursor = None
    try:
        con = get_db_connection()
        cursor = con.cursor(dictionary=True)

        cursor.execute("SELECT COUNT(*) AS count FROM food_items")
        food_count = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) AS count FROM bookings")
        booking_count = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) AS count FROM users WHERE role='user'")
        user_count = cursor.fetchone()['count']
    except Error as exc:
        return f"Could not load admin dashboard: {exc}"
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

    return render_template(
        "Admin/Admin_dasboard.html",
        food_count=food_count,
        booking_count=booking_count,
        user_count=user_count
    )


@admin_bp.route('/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('admin.admin_login'))


@admin_bp.route('/food', methods=['GET', 'POST'])
def manage_food():
    if 'admin' not in session:
        return redirect(url_for('admin.admin_login'))

    con = None
    cursor = None
    try:
        con = get_db_connection()
        cursor = con.cursor(dictionary=True)

        if request.method == 'POST':
            action = request.form.get('action')

            if action == 'add':
                name = request.form['name']
                category = request.form['category']
                price = float(request.form['price'])
                cursor.execute(
                    "INSERT INTO food_items (name, category, price) VALUES (%s,%s,%s)",
                    (name, category, price)
                )
                con.commit()

            elif action == 'edit':
                food_id = int(request.form['food_id'])
                name = request.form['name']
                category = request.form['category']
                price = float(request.form['price'])
                cursor.execute(
                    "UPDATE food_items SET name=%s, category=%s, price=%s WHERE id=%s",
                    (name, category, price, food_id)
                )
                con.commit()

            elif action == 'delete':
                food_id = int(request.form['food_id'])
                cursor.execute("DELETE FROM food_items WHERE id=%s", (food_id,))
                con.commit()

            return redirect(url_for('admin.manage_food'))

        cursor.execute("SELECT * FROM food_items ORDER BY category, name")
        foods = cursor.fetchall()
    except (Error, ValueError) as exc:
        return f"Food management failed: {exc}"
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()

    return render_template("Admin/food_management.html", foods=foods)
