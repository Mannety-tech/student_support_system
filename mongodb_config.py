
from pymongo import MongoClient

uri = "mongodb+srv://mannetymowa54_db_user:BdncPZq1ZGg6WU11@studentsupportsystemdat.545kyrj.mongodb.net/?retryWrites=true&w=majority"

client = MongoClient(uri)

try:
    client.admin.command("ping")
    print("✅ MongoDB Connected Successfully")
except Exception as e:
    print("❌ MongoDB Connection Error:")
    print(e)

db = client["student_support"]

tickets = db["tickets"]

students = db["students_collections"]

announcements_collection = db["announcements"]

