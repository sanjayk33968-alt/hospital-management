# Hospital Management System

A Django + MySQL hospital operations platform for internship task PY-HC-001.

## Features

- Django authentication: sign up, login, logout, protected routes
- Role-aware navigation for administrators, doctors, receptionists, and pharmacists
- Patient registration, search, profiles, allergies, medical history, and appointments
- Appointment scheduling and completion workflow
- Staff and doctor directory
- Ward and bed availability
- Billing and invoice tracking
- Medical records and prescriptions
- Reports dashboard
- Responsive glossy blue clinical UI
- Django admin support

## Stack

- Python 3.10+
- Django 5
- MySQL 8+
- Django ORM
- HTML/CSS/JavaScript templates

## Local setup

### 1. Create and activate a virtual environment

Windows PowerShell:

    py -m venv venv
    .\venv\Scripts\Activate.ps1

### 2. Install dependencies

    py -m pip install -r requirements.txt

If MySQL client compilation is unavailable on Windows, install the MySQL Connector/C build tools or use a compatible mysqlclient wheel.

### 3. Create the MySQL database

Run database.sql in MySQL Workbench, or execute:

    CREATE DATABASE hospital_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

### 4. Configure environment variables

PowerShell example:

    $env:DB_ENGINE="mysql"
    $env:DB_NAME="hospital_db"
    $env:DB_USER="hospital_user"
    $env:DB_PASSWORD="your_password"
    $env:DB_HOST="127.0.0.1"
    $env:DB_PORT="3306"
    $env:SECRET_KEY="replace-with-a-long-secret"
    $env:DEBUG="True"

### 5. Apply Django migrations

    py manage.py migrate
    py manage.py createsuperuser

Migrations create Django authentication tables and all remaining application tables safely.

### 6. Run the application

    py manage.py runserver

### Demo data

To load presentation data for screenshots and testing:

    py manage.py seed_demo

Demo login password: `DemoPass123!`

Demo users include `hospital_admin`, `dr_anna`, `dr_rahul`, `dr_priya`, and `reception_demo`.

Open:
- Login: http://127.0.0.1:8000/login/
- Sign up: http://127.0.0.1:8000/register/
- Admin: http://127.0.0.1:8000/admin/

## Authentication

The project uses Django's built-in authentication system:
- Passwords are hashed by Django.
- CSRF protection is enabled.
- Dashboard and clinical modules require login.
- Logout redirects to the login page.
- Staff profiles drive role-specific navigation through Staff.staff_type.

## Repository and submission

Repository name: Hospital Management

Internship task: PY-HC-001
Task domain: Healthcare / Hospital Management
Database: MySQL 8+
Task submission link: https://www.freeinternships.in/blog/

## Project report and screenshots

- [Hospital Management System Project Report](Hospital_Management_System_Project_Report.docx)
- [Screenshot 1 — Login](screenshots/Screenshot%202026-12-24%20230327.png)
- [Screenshot 2 — Sign up](screenshots/Screenshot%202026-12-24%20230337.png)
- [Screenshot 3 — Dashboard](screenshots/Screenshot%202026-12-24%20230352.png)
- [Screenshot 4 — Patients](screenshots/Screenshot%202026-12-24%20230401.png)
- [Screenshot 5 — Appointments](screenshots/Screenshot%202026-12-24%20230418.png)
- [Screenshot 6 — Patient detail](screenshots/Screenshot%202026-12-24%20230434.png)
- [Screenshot 7 — Billing](screenshots/Screenshot%202026-12-24%20230628.png)

The screenshots document the login, sign-up, dashboard, patients, appointments, patient profile, and billing workflows.

## YouTube Demo

**Hospital Management System Demo Video**  
https://www.youtube.com/watch?v=e1aA2eaR5ug

## Production checklist

Set DEBUG=False, use a strong SECRET_KEY, configure ALLOWED_HOSTS, enable HTTPS, use a managed MySQL database, add role-based permissions, configure backups, and complete a privacy/security review before real patient data is used.

