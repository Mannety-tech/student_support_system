from flask import Flask, render_template, request, redirect, session
from flask_bcrypt import Bcrypt
from mongodb_config import students, tickets, announcements_collection
import sqlite3
from bson import ObjectId

app = Flask(__name__)
app.secret_key = "student_support_system_2026_secure_key"

bcrypt = Bcrypt(app)

MAX_ATTEMPTS = 5


# DATABASE CONNECTION FUNCTION
# Establishes a connection to the SQLite database.
# Uses sqlite3. Row to allow columns to be accessed by name.
# Returns the active database connection object.


def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


# HOME PAGE

@app.route("/")
def home():
    return render_template("home.html")


# SERVICES PAGE

@app.route("/services")
def services():
    return render_template("services.html")


# SIGN UP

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

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()
            return "Email already exists"

        cursor.execute("""
        INSERT INTO users
        (
            full_name,
            email,
            student_id,
            password_hash,
            failed_attempts,
            locked,
            role
        )
        VALUES (?, ?, ?, ?, 0, 0, 'student')
        """,
        (
            fullname,
            email,
            student_id,
            password_hash
        ))

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("signup.html")


# LOGIN

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        if not user:
            conn.close()
            return "User Not Found"

        if user["locked"]:
            conn.close()
            return "Account Locked"

        if bcrypt.check_password_hash(
            user["password_hash"],
            password
        ):

            cursor.execute("""
            UPDATE users
            SET failed_attempts = 0
            WHERE user_id = ?
            """,
            (user["user_id"],))

            conn.commit()

            session["user_id"] = user["user_id"]
            session["full_name"] = user["full_name"]
            session["role"] = user["role"]

            conn.close()

            if user["role"] == "admin":
                return redirect("/admin_dashboard")

            elif user["role"] == "staff":
                return redirect("/staff_dashboard")

            else:
                return redirect("/student_dashboard")

        attempts = user["failed_attempts"] + 1
        locked = 1 if attempts >= MAX_ATTEMPTS else 0

        cursor.execute("""
        UPDATE users
        SET failed_attempts = ?,
            locked = ?
        WHERE user_id = ?
        """,
        (
            attempts,
            locked,
            user["user_id"]
        ))

        conn.commit()
        conn.close()

        return "Invalid Credentials"

    return render_template("login.html")


# FORGOT PASSWORD

@app.route("/forgot_password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        email = request.form["email"]
        student_id = request.form["student_id"]
        new_password = request.form["new_password"]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT *
        FROM users
        WHERE email = ?
        AND student_id = ?
        """,
        (email, student_id))

        user = cursor.fetchone()

        if user:

            password_hash = bcrypt.generate_password_hash(
                new_password
            ).decode("utf-8")

            cursor.execute("""
            UPDATE users
            SET password_hash = ?,
                failed_attempts = 0,
                locked = 0
            WHERE email = ?
            """,
            (password_hash, email))

            conn.commit()
            conn.close()

            return redirect("/login")

        conn.close()
        return "Invalid Email or Student ID"

    return render_template("forgot_password.html")


# STUDENT DASHBOARD

@app.route("/student_dashboard")
def student_dashboard():

    if "user_id" not in session:
        return redirect("/login")

    open_count = tickets.count_documents({
        "student_id": str(session["user_id"]),
        "status": "Open"
    })

    pending_count = tickets.count_documents({
        "student_id": str(session["user_id"]),
        "status": "Pending"
    })

    resolved_count = tickets.count_documents({
        "student_id": str(session["user_id"]),
        "status": "Resolved"
    })

    return render_template(
        "dashboard.html",
        open_count=open_count,
        pending_count=pending_count,
        resolved_count=resolved_count
    )


# STAFF DASHBOARD

@app.route("/staff_dashboard")
def staff_dashboard():

    if "user_id" not in session:
        return redirect("/login")

    if session.get("role") != "staff":
        return "Access Denied"

    total_students = students.count_documents({})

    open_tickets = tickets.count_documents({
        "status": "Open"
    })

    pending_tickets = tickets.count_documents({
        "status": "Pending"
    })

    resolved_tickets = tickets.count_documents({
        "status": "Resolved"
    })

    all_tickets = list(tickets.find())

    return render_template(
        "staff_dashboard.html",
        total_students=total_students,
        open_tickets=open_tickets,
        pending_tickets=pending_tickets,
        resolved_tickets=resolved_tickets,
        tickets=all_tickets
    )


# ADMIN DASHBOARD

@app.route("/admin_dashboard")
def admin_dashboard():

    if "user_id" not in session:
        return redirect("/login")

    if session.get("role") != "admin":
        return "Access Denied"

    print(students.find_one())

    total_students = students.count_documents({})

    open_tickets = tickets.count_documents({
        "status": "Open"
    })

    pending_tickets = tickets.count_documents({
        "status": "Pending"
    })

    resolved_tickets = tickets.count_documents({
        "status": "Resolved"
    })

    high_risk = students.count_documents({
        "risk_level": "High"
    })

    student_list = list(students.find())

    return render_template(
        "admin.html",
        total_students=total_students,
        open_tickets=open_tickets,
        pending_tickets=pending_tickets,
        resolved_tickets=resolved_tickets,
        high_risk=high_risk,
        students=student_list
    )


# CREATE TICKET

@app.route("/create_ticket", methods=["GET", "POST"])
def create_ticket():

    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        ticket = {
            "student_id": str(session["user_id"]),
            "subject": request.form["subject"],
            "message": request.form["message"],
            "status": "Open"
        }

        tickets.insert_one(ticket)

        return redirect("/my_tickets")

    return render_template("create_ticket.html")


# MY TICKETS

@app.route("/my_tickets")
def my_tickets():

    if "user_id" not in session:
        return redirect("/login")

    student_tickets = list(
        tickets.find(
            {"student_id": str(session["user_id"])}
        )
    )

    return render_template(
        "my_tickets.html",
        tickets=student_tickets
    )

# MANAGE USERS
@app.route("/manage_users")
def manage_users():

    if session.get("role") != "admin":
        return "Access Denied"

    student_list = list(students.find())

    return render_template(
        "manage_users.html",
        students=student_list
    )

# DELETE USER
@app.route("/delete_user/<student_id>")
def delete_user(student_id):

    students.delete_one({
        "student_id": student_id
    })

    return redirect("/manage_users")

# ALL TICKETS
@app.route("/all_tickets")
def all_tickets():

    print(tickets.find_one())

    ticket_list = list(tickets.find())

    return render_template(
        "all_tickets.html",
        tickets=ticket_list
    )

# REPORTS
@app.route("/reports")
def reports():

    total_students = students.count_documents({})
    high_risk = students.count_documents({
        "risk_level": "High"
    })

    low_risk = students.count_documents({
        "risk_level": "Low"
    })

    return render_template(
        "reports.html",
        total_students=total_students,
        high_risk=high_risk,
        low_risk=low_risk
    )

# ANNOUNCEMENTS
@app.route("/announcements", methods=["GET", "POST"])
def announcements():

    if request.method == "POST":

        announcements_collection.insert_one({
            "message": request.form["message"]
        })

        return redirect("/announcements")

    all_announcements = list(
        announcements_collection.find()
    )

    return render_template(
        "announcements.html",
        announcements=all_announcements
    )


# PROFILE

@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect("/login")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE user_id=?",
        (session["user_id"],)
    )

    user = cursor.fetchone()

    conn.close()

    return render_template(
        "profile.html",
        user=user
    )


# CHECK USERS

@app.route("/check_users")
def check_users():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT user_id,
           full_name,
           email,
           student_id
    FROM users
    """)

    users = cursor.fetchall()

    conn.close()

    return str([dict(user) for user in users])


# OPEN TICKETS
@app.route("/open_tickets")
def open_tickets():

    if "user_id" not in session:
        return redirect("/login")

    ticket_list = list(
        tickets.find({"status": "Open"})
    )

    return render_template(
        "open_tickets.html",
        tickets=ticket_list
    )


# PENDING TICKETS
@app.route("/pending_tickets")
def pending_tickets():

    if "user_id" not in session:
        return redirect("/login")

    ticket_list = list(
        tickets.find({"status": "Pending"})
    )

    return render_template(
        "pending_tickets.html",
        tickets=ticket_list
    )


# RESOVED TICKETS
@app.route("/resolved_tickets")
def resolved_tickets():

    if "user_id" not in session:
        return redirect("/login")

    ticket_list = list(
        tickets.find({"status": "Resolved"})
    )

    return render_template(
        "resolved_tickets.html",
        tickets=ticket_list
    )


# UPDATE TICKET STATUS
@app.route("/update_ticket/<ticket_id>/<status>")
def update_ticket(ticket_id, status):

    if "user_id" not in session:
        return redirect("/login")

    if session.get("role") not in ["staff", "admin"]:
        return "Access Denied"

    tickets.update_one(
        {"_id": ObjectId(ticket_id)},
        {"$set": {"status": status}}
    )

    return redirect("/staff_dashboard")


@app.route("/check_mongodb")
def check_mongodb():

    try:
        students.find_one()
        return "MongoDB Connected"

    except Exception as e:
        return str(e), 500


@app.route("/test_ticket")
def test_ticket():

    return "Ticket Route Working"


# ACADEMIC SUPPORT

@app.route("/academic_support")
def academic_support():
    return render_template("academic_support.html")


# WELLBEING SERVICES

@app.route("/wellbeing_services")
def wellbeing_services():
    return render_template("wellbeing_services.html")


# FEEDBACK

@app.route("/feedback")
def feedback():
    return render_template("feedback.html")


# KNOWLEDGE BASE

@app.route("/knowledge_base")
def knowledge_base():
    return render_template("knowledge_base.html")


# AI ASSISTANT

@app.route("/ai_assistant")
def ai_assistant():
    return render_template("ai_assistant.html")


# LOGOUT

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
    
