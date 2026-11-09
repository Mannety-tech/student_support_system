import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mannety2009@",
    database="student_support_system"
)

print("Connected successfully!")

conn.close()