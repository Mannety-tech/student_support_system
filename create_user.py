from flask_bcrypt import Bcrypt
import sqlite3

bcrypt = Bcrypt()

# User details
username = "Test User"
email = "test@student.ac.uk"
password = "Password123"
role = "Student"

# Generate password hash
password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

# Connect to SQLite database
conn = sqlite3.connect("student_support_system.db")
cursor = conn.cursor()

# Check if email already exists
cursor.execute(
    "SELECT id FROM users WHERE email = ?",
    (email,)
)

existing_user = cursor.fetchone()

if existing_user:
    print(f"User with email '{email}' already exists.")
else:
    cursor.execute("""
        INSERT INTO users
        (username, email, password_hash, role)
        VALUES (?, ?, ?, ?)
    """, (
        username,
        email,
        password_hash,
        role
    ))

    conn.commit()
    print("User created successfully!")

conn.close()