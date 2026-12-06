
Secure Student Support System
Secure Software Development Lifestyle (SSDLC) Project

Student: Mannety Mowa
Student ID: 2305046
Programme: MSc Data Science and Artificial Intelligence
Leeds Trinity University


Project Overview

The Secure Student Support System is a web-based application developed using secure development principles to improve communication between students, support staff, and university administrators.

The system enables:

Student registration and authentication
Support ticket creation and tracking 
Staff support management
Administrator system monitoring 
Student wellbeing moniroring 
Risk-level identification
Reporting and analytics
Secure role-based access control


The project was developed following the Secure Software Development Lifecycle (SSDLC), ensuring security was incorporated throughout requirements analysis, design, implementation,testing and evaluation.

Technologies Used
Technology Purpose
Python Backend Development
Flask Web Framework
SQLite User Authentication Database
MongoDB Atlas Student Records and Ticket Management 
Flask-Bcrypt   Password Hashing
Bootstrap 5 User Interface Design 
Git & Github    Version Control
HTML/CSS Front-End Development
Unittest   Application Testing 
Software Requirements 

Before running the system, I Installed:

Python 3.14.7
Visual Studio Code
MongoDB Atlas Account
SQLite 
Github Account 
Git

Clone the repository:

Shell
git clone https://github.com/Mannety-tech/student_support_system


Navigate to the project folder:

Shell
cd student_support_system

Install the required python packages;

Navigate to the project folder:

Shell
pip install flask
pip install flask-bcrypt
pip install pymongo

or:
Shell
pip install -r requirements.txt
Database Configuration
SQLite

SQLite is used to store:

User accounts
Authentication information
Roles 
Password hashes
Failed login attempts

Database file:

Plain Text
database.db
MongoDB Atlas 

MongoDB Atlas stores:

Student datasets 
Student wellbeing records
Support tickets 
Risk-level information
Announcements

MongoDB User details:

mannetymowa54_db_user

BdncPZq1ZGg6WU11


mongodb+srv://mannetymowa54_db_user:BdncPZq1ZGg6WU11@studentsupportsystemdat.545kyrj.mongodb.net/

Example collections:

Plain Text
Students
tickets
announcements
Running the application

Start the Flask application:

Shell
py app.py

When the application starts successfully, open 

Plain Text 
http://127.0.0.1:5000



in a web browser.

Application Features
Student Features
Register an account 
Login securely
Submit support tickets
View ticket status
Access support resources
View personal dashboard
Staff Features
Access staff dashboard
Monitor support cases
View student support information
View open, pending and resolved tickets
Monitor high-risk students
Administrator Features
Access administrator dashboard
Manage users
View support tickets
Generate system reports
Post announcements
Monitor student risk analytics 
Security Features

The application includes multiple security controls:

Password  Hashing 

Passwords are hashed using:
Python 
bcrypt.generate_password_hash()
Account Lockout 

User accounts are automatically locked after:

Python
MAX_aTTEMPTS = 5

failed login attempts.

Role-Based Access Control

Users are assigned roles:

Student
Staff
Administrator

Administrative resources are protected using role validation.

Session Management

Authenticated sessions are maintained using:

Python
session["user_id"]
session["role"]
Database Separation

Authentication data and operational data are separated between:

SQLite
MongoDB Atlas

to reduce security risk.

System Architecture
Architecture Diagram




to reduce security risk.

System Architecture
Architecture Diagram

Insert Architecture Diagram Here

images/system_architecture.png

Trust Boundary Diagram

Insert Trust Boundary Diagram Here

images/trust_boundary.png

User Interface Screenshots
Home Page

Insert Screenshot

screenshots/homepage.png

Student Dashboard

Insert Screenshot

screenshots/student_dashboard.png

Staff Dashboard

Insert Screenshot

screenshots/staff_dashboard.png

Admin Dashboard

Insert Screenshot

screenshots/admin_dashboard.png

Manage Users

Insert Screenshot

screenshots/manage_users.png

Reports

Insert Screenshot

screenshots/reports.png

Announcements

Insert Screenshot

screenshots/announcements.png


Testing 

Testing was performed using Python's unittest framework.

Test Coverage
Home Page
Login Page
Signup Page
Forgot Password
Student Dashboard
Staff Dashboard
Admin Dashboard
MongoDB Connectivity
SQLite Connectictivity
Ticket Management
Example Result
Plain Text

PS C:\Users\fidel\OneDrive\Desktop\student_support_system> py -m unittest test_app.py
✅ MongoDB Connected Successfully
............
----------------------------------------------------------------------
Ran 12 tests in 0.229s

OK

All tests passed successfully.


Future Improvements 

Future enhancements may include:

Multi-Factor Authentication (MFA)
Email Verification
CSRF Protection
Audit Logging
Advanced Reporting 
AI_Powered Student Risk Prediction
Automated Wellbeing Analytics
Github Version Control

Github was used throughout development to support iterative and secure development practices.


Development milestones included:
Initial Flask Setup
User Registration
Secure Login System
Password Reset Feature
MongoDB Integration
SQLite Integration
Dashboard Development
Role-Based Access Control
Ticket Management
Reporting Features
Announcement System
Unit Testing 
Author


Mannety Mowa
Student ID: 2305046
MSc Data Science and Artificial Intelligence 
Leeds Trinity University

