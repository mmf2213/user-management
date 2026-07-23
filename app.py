import streamlit as st
import db_helper as db
import validation as val

st.set_page_config(page_title="User Management System", page_icon="🔒", layout="centered")

# Initialize Session State
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "username" not in st.session_state:
    st.session_state["username"] = ""

# --- NAVIGATION SIDEBAR ---
st.sidebar.title("Navigation")
if not st.session_state["logged_in"]:
    choice = st.sidebar.radio("Go to", ["Login", "Signup"])
else:
    choice = "Welcome Page"
    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.rerun()

# --- SIGNUP PAGE ---
if choice == "Signup":
    st.title("📝 Create an Account")
    
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    re_password = st.text_input("Re-type Password", type="password")
    
    if st.button("Register"):
        # Validations
        u_valid, u_msg = val.validate_username(username)
        p_valid, p_msg = val.validate_password(password)
        
        if not u_valid:
            st.warning(u_msg)
        elif db.check_username_exists(username):
            st.error("Username already exists! Please choose another.")
        elif not p_valid:
            st.warning(p_msg)
        elif password != re_password:
            st.error("Passwords do not match!")
        else:
            if db.register_user(username, password):
                st.success("Registration successful! Please go to the Login page.")
            else:
                st.error("Failed to register user. Please check database connection.")

# --- LOGIN PAGE ---
elif choice == "Login":
    st.title("🔑 Login")
    
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    
    if st.button("Login"):
        if not username or not password:
            st.warning("Please fill in all fields.")
        else:
            success, message = db.authenticate_user(username, password)
            if success:
                st.session_state["logged_in"] = True
                st.session_state["username"] = username
                st.success(message)
                st.rerun()
            else:
                st.error(message)

# --- WELCOME PAGE (LOGGED IN) ---
elif choice == "Welcome Page":
    st.title(f"👋 Welcome, {st.session_state['username']}!")
    
    tab1, tab2 = st.tabs(["Update Account", "Delete Account"])
    
    # Update Account Tab
    with tab1:
        st.subheader("Update Credentials")
        new_username = st.text_input("New Username", value=st.session_state["username"])
        new_password = st.text_input("New Password", type="password")
        re_new_password = st.text_input("Re-type New Password", type="password")
        
        if st.button("Update Account"):
            u_valid, u_msg = val.validate_username(new_username)
            p_valid, p_msg = val.validate_password(new_password)
            
            if not u_valid:
                st.warning(u_msg)
            elif not p_valid:
                st.warning(p_msg)
            elif new_password != re_new_password:
                st.error("Passwords do not match!")
            else:
                success, msg = db.update_user_account(
                    st.session_state["username"], new_username, new_password
                )
                if success:
                    st.session_state["username"] = new_username
                    st.success(msg)
                else:
                    st.error(msg)

    # Delete Account Tab
    with tab2:
        st.subheader("Delete Account")
        st.warning("⚠️ Warning: This action is permanent and cannot be undone!")
        confirm = st.checkbox("I confirm that I want to delete my account permanently.")
        
        if st.button("Delete My Account", type="primary"):
            if confirm:
                if db.delete_user_account(st.session_state["username"]):
                    st.success("Account deleted successfully.")
                    st.session_state["logged_in"] = False
                    st.session_state["username"] = ""
                    st.rerun()
                else:
                    st.error("Failed to delete account.")
            else:
                st.info("Please check the confirmation box to proceed.")