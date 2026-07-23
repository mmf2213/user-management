# User Management System (Streamlit + MySQL)

A full-stack User Management System built with **Python**, **Streamlit**, and **MySQL**. This application allows users to register, log in, update their profile credentials, and delete their accounts with full database integration and input validation.

---

## 🚀 Features

- **User Signup:**
  - Enforces minimum 5-character username length.
  - Checks for username uniqueness in MySQL.
  - Enforces strong password rules (min 8 characters, uppercase, lowercase, number, special character).
  - Validates password matching.
- **User Login:**
  - Secure credential verification against MySQL records.
  - Informative error messages for non-existent users or incorrect passwords.
- **Welcome Page / Dashboard:**
  - Personalized welcome screen upon login.
  - **Update Account:** Change username or password with live validation.
  - **Delete Account:** Permanent removal from database with double confirmation.

---

## 🛠️ Tech Stack

- **Frontend / UI:** Streamlit
- **Backend Logic:** Python 3.x
- **Database:** MySQL
- **Database Connector:** `mysql-connector-python`

---

## 📂 Project Structure

```text
user_management_app/
│  
├── signup.png        # Image 1: Signup Page UI
├── login.png         # Image 2: Login Page UI
├── welcome.png       # Image 3: Welcome Dashboard UI
├── update_delete.png # Image 4: Delete Account UI
│
├── schema.sql            # SQL script to initialize database and tables
├── config.py            # MySQL database configuration
├── db_helper.py         # Database CRUD operations
├── validation.py        # Username & password validation rules
├── app.py               # Main Streamlit web application
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## ⚙️ Installation & Setup

1. **Prerequisites**
Ensure you have Python 3.10+ and MySQL Server installed on your system.

2. **Database Setup**
Execute the schema.sql script in MySQL Workbench or MySQL CLI:

```text
CREATE DATABASE IF NOT EXISTS user_management_db;
USE user_management_db;CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
3. Install Dependencies
Run the following command in your terminal:

```text
pip install -r requirements.txt
```

4. Configure Database Connection
Open config.py and update your MySQL credentials:

```text
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "user_management_db",
    "port": 3306
}
```
▶️ Running the Application
To launch the Streamlit app, run:

```text
python -m streamlit run app.py
```
Open your browser and navigate to http://localhost:8501.

📸 Output & Screenshots
1. User Registration (Signup)
Form validating password rules and unique username.

![Signup Page](screenshots/signup.png)

2. User Login
Secure login interface with error handling for invalid credentials.

![Login Page](screenshots/login.png)

3. Welcome Page & Dashboard
Personalized dashboard upon successful authentication.

![Welcome Page](screenshots/welcome.png)

4. Update Account & Delete Account Options
Tabbed menu allowing live profile edits and account deletion confirmation.

![Update and Delete Account](screenshots/update_delete.png)