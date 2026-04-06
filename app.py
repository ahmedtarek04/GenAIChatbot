import streamlit as st
import json
import pandas as pd
from hashlib import sha256
from DB import Database
from student import Student
from chatbot import Chatbot


db = Database()
chatbot = Chatbot(db)


#hash password function
def hash_password(password):
    return sha256(password.encode()).hexdigest()

#load admin credentials function
def load_admin():
    with open("credentials.json", "r") as f:
        return json.load(f)

#load users function
def load_users():
    with open("users.json", "r") as f:
        return json.load(f)

#save users function
def save_users(users):
    with open("users.json", "w") as f:
        json.dump(users, f, indent=4)


# Streamlit app
st.title("Student Management System")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "role" not in st.session_state:
    st.session_state.role = None
if "username" not in st.session_state:
    st.session_state.username = None


def logout():
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.username = None


if not st.session_state.logged_in:
    menu = st.sidebar.selectbox("Menu", ["Login", "Register"])

    if menu == "Register":
        st.subheader("User Registration")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Register"):
            users = load_users()

            if username in users:
                st.error("User already exists")
            else:
                users[username] = {
                    "password": hash_password(password)
                }
                save_users(users)
                st.success("Registration successful!")

    elif menu == "Login":
        st.subheader("Login")

        role = st.selectbox("Login as", ["Admin", "User"])
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if role == "Admin":
                admin_data = load_admin()["admin"]

                if (username == admin_data["username"] and
                        hash_password(password) == admin_data["password"]):
                    st.session_state.logged_in = True
                    st.session_state.role = "Admin"
                    st.session_state.username = username
                    st.success("Admin Login Successful")
                    st.rerun()
                else:
                    st.error("Invalid Admin Credentials")

            elif role == "User":
                users = load_users()

                if username in users and hash_password(password) == users[username]["password"]:
                    st.session_state.logged_in = True
                    st.session_state.role = "User"
                    st.session_state.username = username
                    st.success("User Login Successful")
                    st.rerun()
                else:
                    st.error("Invalid User Credentials")

else:
    st.sidebar.write(f"Logged in as: {st.session_state.username} ({st.session_state.role})")
    if st.sidebar.button("Logout"):
        logout()
        st.rerun()

    if st.session_state.role == "Admin":
        st.subheader("Admin Dashboard")

        option = st.selectbox("Select Option",
                              ["Add Student",
                               "View Students",
                               "Update Student",
                               "Delete Student"])

        if option == "Add Student":
            name = st.text_input("Name")
            age = st.number_input("Age", min_value=1)
            grade = st.text_input("Grade")

            if st.button("Add"):
                student = Student(name=name, age=age, grade=grade)
                if db.insert_student(student):
                    st.success("Student Added")
                else:
                    st.error("Could not add student. Check database connection/settings.")

        elif option == "View Students":
            students = db.get_all_students()
            if students:
                st.write(f"Total Students: {len(students)}")
                st.table(students)
                
                # Download as CSV
                df = pd.DataFrame(students)
                csv_data = df.to_csv(index=False)
                st.download_button(
                    label="Download Students as CSV",
                    data=csv_data,
                    file_name="students_data.csv",
                    mime="text/csv"
                )
            else:
                st.info("No students in the database")

        elif option == "Update Student":
            student_id = st.number_input("Student ID", min_value=1)
            name = st.text_input("New Name")
            age = st.number_input("New Age", min_value=1)
            grade = st.text_input("New Grade")

            if st.button("Update"):
                student = Student(student_id, name, age, grade)
                if db.update_student(student):
                    st.success("Student Updated")
                else:
                    st.error("Could not update student. Check database connection/settings.")

        elif option == "Delete Student":
            student_id = st.number_input("Student ID", min_value=1)

            if st.button("Delete"):
                if db.delete_student(student_id):
                    st.success("Student Deleted")
                else:
                    st.error("Could not delete student. Check database connection/settings.")

    elif st.session_state.role == "User":
        st.subheader("Chatbot")
        user_input = st.text_input("Ask something")

        if st.button("Send"):
            response = chatbot.get_response(user_input)
            st.text(response)