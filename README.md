Secure Student Support System
Secure Software Development Lifecycle (SSDLC) Report
Module: Secure Software Development
Student: Mannety Mowa
Student ID: 2305046
Programme: MSc Data Science and Artificial Intelligence
Institution: Leeds Trinity University
1. Introduction

The Student Support System is a secure web-based application developed to improve communication between students, university support staff and administrators. The system enables students to register, authenticate securely, submit support requests and monitor the status of their requests. Staff members can manage student support activities, while administrators can monitor system usage, student wellbeing records and support analytics.

The application was developed using Python and Flask, with data stored using SQLite and MongoDB Atlas. Security requirements were incorporated throughout development using the Secure Software Development Lifecycle (SSDLC), ensuring that security was considered during requirements analysis, design, implementation, testing and evaluation.

2. Business Requirements Specification

The client required a system capable of improving student support services by providing a centralised platform for communication and issue tracking.

Functional Requirements

The system shall:

Allow students to register and create an account.
Allow users to securely log into the system.
Allow students to create support tickets.
Allow students to view submitted tickets.
Allow staff members to monitor support requests.
Allow administrators to monitor system activity.
Provide separate dashboards for students, staff and administrators.
Store student support information securely.
Generate basic support analytics.
Non-Functional Requirements

The system shall:

Maintain confidentiality of user credentials.
Protect student information from unauthorised access.
Provide a user-friendly and responsive interface.
Support multiple user roles.
Maintain availability through secure database design.
Be scalable for future development and integration of AI features.
3. Security Requirements Specification

Security requirements were derived from the business requirements and threat analysis.

The system shall:

Store passwords securely using hashing.
Restrict system access according to user roles.
Lock accounts after repeated failed login attempts.
Protect user sessions after authentication.
Prevent unauthorised access to administrative resources.
Separate authentication data from operational data.
Validate user inputs before processing.
4. System Architecture

The Student Support System follows a three-tier architecture.

Plain Text
Users
(Student / Staff / Admin)
|
|
v
 
=========================
Trust Boundary
=========================
 
|
v
 
Flask Web Application
 
Authentication
Role Management
Session Management
 
/ \
/ \
 
v v
 
SQLite Database MongoDB Atlas
 
Users Student Records
Credentials Support Tickets
Roles Analytics
Security Data Wellbeing Data
5. Trust Boundaries

A trust boundary exists between external users and the application.

Students, staff and administrators are considered untrusted entities because user input may be malicious, invalid or manipulated.

All requests must pass through the Flask application before database resources can be accessed.

Security controls are enforced at this boundary through:

User authentication
Role-based access control
Session validation
Input validation

This design prevents direct interaction between users and the underlying databases.

6. Database Design and Justification
SQLite Database

SQLite was selected for authentication and user account management because it provides a lightweight relational database suitable for structured security-related information.

The SQLite database stores:

Field	Purpose
user_id	User identification
full_name	User name
email	Login credential
student_id	Unique identifier
password_hash	Secure password storage
failed_attempts	Brute-force protection
locked	Account lock status
role	Access control
Justification

A relational database structure is appropriate because authentication data has fixed relationships and requires high consistency.

MongoDB Atlas Database

MongoDB Atlas was selected for support tickets and student records.

MongoDB stores:

Student datasets
Support tickets
Student wellbeing records
Analytics data
Future AI training data
Justification

MongoDB uses a flexible document structure that allows new fields to be added without restructuring the database schema. This makes it suitable for student support systems where requirements may evolve over time.

7. Threat Analysis

Threat modelling was performed to identify potential attacks against the application.

Threat	Impact	Mitigation
Brute-force attack	Account compromise	Account lockout after 5 failed attempts
Credential theft	Unauthorised access	Password hashing using BCrypt
Privilege escalation	Access to restricted resources	Role-Based Access Control
Session hijacking	Account misuse	Session validation
Unauthorised administrator access	Data breach	Protected routes
Database compromise	Credential disclosure	Password hashing
Invalid input attacks	Application instability	Server-side validation
8. Secure Programming Techniques

Multiple secure coding techniques were implemented throughout the project.

8.1 Password Hashing

The Flask-Bcrypt library was used to hash passwords before storage.

Example:

Python
password_hash = bcrypt.generate_password_hash(
password
).decode("utf-8")
Justification

Password hashing ensures that passwords are never stored in plain text, reducing the impact of a database compromise.

8.2 Role-Based Access Control (RBAC)

Three user roles were implemented:

Student
Staff
Administrator

Example:

Python
if session.get("role") != "admin":
return "Access Denied"
Justification

RBAC prevents users from accessing resources outside their authorisation level.

8.3 Secure Session Handling

Flask sessions are used to maintain authentication state.

Example:

Python
session["user_id"]
session["role"]
Justification

Unauthenticated users are prevented from accessing protected pages.

8.4 Account Lockout Mechanism

The application tracks failed login attempts.

Example:

Python
MAX_ATTEMPTS = 5

Accounts exceeding the threshold are automatically locked.

Justification

This reduces the effectiveness of brute-force password attacks.

9. Implementation

The system was developed using:

Technology	Purpose
Python	Backend Logic
Flask	Web Framework
SQLite	Authentication Database
MongoDB Atlas	Support Data Storage
Flask-Bcrypt	Password Hashing
Bootstrap 5	User Interface
GitHub	Version Control
10. User Interface Design

The application includes visually distinct dashboards for:

Student Dashboard

Allows students to:

View personal information
Submit support requests
Review support ticket status
Staff Dashboard

Allows staff to:

Monitor support cases
View student support records
Identify high-risk students
Generate reports
Admin Dashboard

Allows administrators to:

Manage users
View system analytics
Monitor student records
Review ticket activity

Bootstrap 5 was used to provide a responsive and professional user interface.

11. Testing Strategy

Testing was conducted using Python's built-in unittest framework.

Test Coverage

The following functionality was tested:

Home page loading
Services page loading
Login page loading
Signup page loading
Forgot password page loading
Invalid login attempts
Student dashboard access protection
Staff dashboard access protection
Admin dashboard access protection
MongoDB connectivity
SQLite database connectivity
Support ticket functionality
Results
Plain Text
Ran 12 tests in 0.296s
 
OK

All tests passed successfully.

Conclusion

The tests demonstrate that core system functionality and security controls operate as expected.

12. GitHub Version Control

GitHub was used throughout development to support version control and iterative improvement.

Example development milestones included:

Initial Flask project setup
User registration implementation
Login system development
SQLite integration
MongoDB Atlas integration
Dashboard creation
Role-based access control
Password reset implementation
Testing implementation
Security improvements

Regular commits provided evidence of progressive development in accordance with SSDLC principles.

13. Residual Risk Assessment

Although several security controls have been implemented, some residual risks remain.

Risk	Residual Impact
Weak passwords	User accounts may still be vulnerable
Phishing attacks	Credentials may be stolen
Session theft	Sessions could be compromised
Insider misuse	Authorised users may misuse permissions
Future Improvements

Future versions could incorporate:

Multi-factor authentication (MFA)
Email verification
Password complexity enforcement
Audit logging
CSRF protection
AI-powered risk prediction
Automated student wellbeing analytics
14. Evaluation

The project successfully met the functional and security requirements identified during the requirements phase.

The system demonstrates:

Secure authentication
Role-based access control
Secure password storage
Session management
Ticket management functionality
Multi-database architecture
Unit testing
Version control practices

The use of SQLite and MongoDB provided a secure and scalable architecture suitable for future expansion.

The project therefore satisfies the objectives of the Secure Software Development Lifecycle while providing a robust foundation for future development of AI-driven student support services.

15. References
Flask Documentation. https://flask.palletsprojects.com/
MongoDB Atlas Documentation. https://www.mongodb.com/docs/atlas/
SQLite Documentation. https://www.sqlite.org/docs.html
Flask-Bcrypt Documentation. https://flask-bcrypt.readthedocs.io/
OWASP Top 10 Web Application Security Risks. https://owasp.org/www-project-top-ten/
Bootstrap Documentation. https://getbootstrap.com/docs/5.3/
Author

Mannety Mowa
 Student ID: 2305046
 MSc Data Science and Artificial Intelligence
 Leeds Trinity University