import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def get_db_connection():
    """Establishes and returns a connection to MySQL database."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"Database Connection Error: {e}")
        return None

def check_username_exists(username: str) -> bool:
    """Checks if a username already exists in database."""
    conn = get_db_connection()
    if not conn:
        return False
    
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    
    cursor.close()
    conn.close()
    return result is not None

def register_user(username: str, password: str) -> bool:
    """Inserts a new user record into database."""
    conn = get_db_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        conn.commit()
        return True
    except Error as e:
        print(f"Error registering user: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def authenticate_user(username: str, password: str) -> tuple[bool, str]:
    """
    Authenticates user.
    Returns: (success_status, message)
    """
    conn = get_db_connection()
    if not conn:
        return False, "Database connection failed."
    
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if not user:
        return False, "Username does not exist."
    if user["password"] != password:
        return False, "Incorrect password."
    
    return True, "Login successful!"

def update_user_account(old_username: str, new_username: str, new_password: str) -> tuple[bool, str]:
    """Updates user credentials in database."""
    conn = get_db_connection()
    if not conn:
        return False, "Database connection failed."
    
    # If username is changed, ensure the new username isn't taken by someone else
    if old_username != new_username and check_username_exists(new_username):
        return False, "New username is already taken."
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET username = %s, password = %s WHERE username = %s",
            (new_username, new_password, old_username)
        )
        conn.commit()
        return True, "Account details updated successfully!"
    except Error as e:
        return False, f"Error updating account: {e}"
    finally:
        cursor.close()
        conn.close()

def delete_user_account(username: str) -> bool:
    """Deletes user from database."""
    conn = get_db_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE username = %s", (username,))
        conn.commit()
        return True
    except Error as e:
        print(f"Error deleting user: {e}")
        return False
    finally:
        cursor.close()
        conn.close()