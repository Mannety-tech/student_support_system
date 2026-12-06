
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

Demo Accounts Logins

Student 
1234@leedstrinity.ac.uk
pawword: Student123!

Staff 
123456@leedstrinity.ac.uk
password: Staff123!

Admin
2305046@leedstrinity.ac.uk
password: MynewAdmin123!


System Architecture
Architecture Diagram

![System Architecture](image-1.png)



Trust Boundary Diagram 

![Trust boundary diagram](image.png)


Home page screenshots 
![Home page](<Screenshot 2026-12-06 030522-1.png>)

Student Dashboard 
![Student Screeshot](<Screenshot 2026-12-06 030138-1.png>)

Admin Dashboard
![Admin Screenshot](<Screenshot 2026-12-06 030413-1.png>)

Staff Dashboard
![Staff Screenshot](<Screenshot 2026-12-06 030238-1.png>)

Services
![Services screenshot](<Screenshot 2026-12-06 030535-1.png>)

Commit history on github 
![commit history](<Screenshot 2026-12-06 192011.png>)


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


References 
1.	Flask Documentation. (2026). Flask Web Development Documentation. Available at: https://flask.palletsprojects.com/en/stable/ Accessed on the 20/11/2026.
2.	MongoDB Documentation. (2026). MongoDB Atlas Documentation. Available at: https://www.mongodb.com/docs/atlas/ Accessed on the 22/11/2026.
3.	SQLite Documentation. (2026). SQLite Documentation. Available at https://www.sqlite.org/docs.html Accessed on the 25/11/2026.
4.	Flask-Bcrypt Documentation. (2026). Flask_Bcrypt Documentation. Available at: https://flask-bcrypt.readthedocs.io/en/1.0.1/  Accessed on 01/12/2026.
5.	OWASP Foundation. (2025). OWASP Top 10 Web Application Security Risks. Available at: https://top10.owasp.org/2025/  Accessed on 23/11/2026.
6.	Bootstrap Team. (2026). Bootstrap 5 Documentation. Available at: https://getbootstrap.com/docs/5.3/getting-started/introduction/ Accessed on 02/12/2026.
7.	GitHub Docs.(2026). GitHub Documentation. Available at: https://docs.github.com/en Accessed on 29/11/2026.
8.	I used Microsoft Copilot to suggest ways to break the assessment into smaller tasks. I created and completed all work myself.



Mannety Mowa
Student ID: 2305046
MSc Data Science and Artificial Intelligence 
Leeds Trinity University

