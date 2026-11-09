from flask import Flask, render_template, request, redirect, session
from flask_bcrypt import Bcrypt
import sqlite3

app = Flask(__name__)
app.secret_key = "ChangeThisSecretKey"

bcrypt = Bcrypt(app)

MAX_ATTEMPTS = 5


def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


# Homepage
@app.route("/")
def home():
    return render_template("home.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        student_id = request.form["student_id"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            return "Passwords do not match"

        password_hash = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO users
        (
            full_name,
            email,
            student_id,
            password_hash,
            failed_attempts,
            locked
        )
        VALUES (?, ?, ?, ?, 0, 0)
        """, (
            fullname,
            email,
            student_id,
            password_hash
        ))

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("signup.html")


# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT *
            FROM users
            WHERE email = ?
        """, (username,))

        user = cursor.fetchone()

        if user:

            user_id = user["user_id"]
            password_hash = user["password_hash"]
            attempts = user["failed_attempts"]
            locked = user["locked"]

            if locked:
                conn.close()
                return "Account Locked"

            if bcrypt.check_password_hash(
                password_hash,
                password
            ):

                cursor.execute("""
                    UPDATE users
                    SET failed_attempts = 0
                    WHERE user_id = ?
                """, (user_id,))

                conn.commit()

                session["user_id"] = user_id

                conn.close()

                return redirect("/dashboard")

            else:

                attempts += 1

                if attempts >= MAX_ATTEMPTS:
                    locked = 1
                else:
                    locked = 0

                cursor.execute("""
                    UPDATE users
                    SET failed_attempts = ?,
                        locked = ?
                    WHERE user_id = ?
                """, (
                    attempts,
                    locked,
                    user_id
                ))

                conn.commit()
                conn.close()

                return "Invalid Credentials"

        conn.close()
        return "User Not Found"

    return render_template("login.html")


# Dashboard
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(debug=True)
    
