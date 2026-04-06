# Student Database Management System

A comprehensive web-based student management system built with Python and Streamlit, featuring role-based access control and an intelligent chatbot for querying student data.

## Features

### Admin Features
- **User Authentication**: Secure admin login with hashed passwords
- **CRUD Operations**: Complete Create, Read, Update, Delete operations for student records
- **Student Management**: Add, view, update, and delete student information
- **Data Visualization**: View all students in an organized table format

### User Features
- **User Registration & Login**: Secure user account creation and authentication
- **Interactive Chatbot**: Query student database using natural language
- **Data Insights**: View statistics and information about students
- **Multiple Query Types**: Support for various search and filter operations

### Chatbot Capabilities
The chatbot supports the following queries:
- **List all students** - Display complete student roster
- **Count students** - Get total number of students
- **Average age** - Calculate average age of all students
- **Find oldest/youngest** - Identify students by age extremes
- **Grade distribution** - View breakdown of students by grade
- **Search by grade** - Find all students in a specific grade
- **Search by age** - Find all students of a specific age
- **Search by ID** - Look up student by their ID number
- **Search by name** - Find students by name (partial match supported)

## Technologies Used

- **Python 3.x**
- **Streamlit** - Web application framework
- **MySQL** - Database management system
- **MySQLdb (mysqlclient)** - MySQL database connector
- **Pandas** - Data manipulation and CSV handling
- **JSON** - User credentials storage

## Project Structure

```
GenAI project 1/
├── app.py              # Main Streamlit application
├── chatbot.py          # Chatbot logic and query handling
├── DB.py               # Database connection and operations
├── student.py          # Student data model
├── database.py         # Additional database utilities
├── credentials.json    # Admin login credentials
├── users.json          # Registered user credentials
├── setup_database.sql  # SQL script for database initialization
├── README.md           # Project documentation
└── myenv/              # Python virtual environment
```

## Installation

### Prerequisites
- Python 3.7 or higher
- MySQL Server installed and running
- pip (Python package installer)

### Step 1: Clone or Download the Project
```bash
cd "C:\Users\ahmed\OneDrive\Desktop\GenAI project 1"
```

### Step 2: Create and Activate Virtual Environment
```bash
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

### Step 3: Install Required Packages
```bash
pip install streamlit mysqlclient pandas
```

### Step 4: Set Up MySQL Database
Run the following SQL commands in MySQL:

```sql
CREATE DATABASE IF NOT EXISTS student_db;
USE student_db;

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    grade VARCHAR(50) NOT NULL
);
```

Or use the provided SQL file:
```bash
mysql -u root -p < setup_database.sql
```

### Step 5: Configure Database Connection
Edit `DB.py` if your MySQL configuration differs:
```python
def __init__(self, host="localhost", user="root", password="", database="student_db"):
```

## Usage

### Running the Application

1. Activate the virtual environment:
```bash
.\myenv\Scripts\Activate.ps1
```

2. Start the Streamlit application:
```bash
streamlit run app.py
```

3. Open your browser and navigate to:
```
http://localhost:8501
```

### Default Login Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin`

**User Account:**
- Register a new user through the Registration page

## How to Use

### For Administrators

1. **Login** as Admin using the credentials above
2. Select from the following options:
   - **Add Student**: Enter student details manually
   - **View Students**: See all students in the database
   - **Update Student**: Modify existing student information
   - **Delete Student**: Remove a student from the database


### For Regular Users

1. **Register** a new account or **Login** with existing credentials
2. Use the **Chatbot** to query student information
3. View **Dashboard Statistics** including:
   - Total number of students
   - Average age
   - Number of different grades

### Chatbot Query Examples

Try these queries in the chatbot:
```
- show all students
- how many students?
- average age
- oldest student
- youngest student
- grade distribution
- students in grade A
- students age 20
- find id 5
- search name john
- help
```

## Database Schema

### Students Table
| Column | Type | Description |
|--------|------|-------------|
| id | INT | Primary key, auto-increment |
| name | VARCHAR(100) | Student name |
| age | INT | Student age |
| grade | VARCHAR(50) | Student grade |

## Security Features

- **Password Hashing**: All passwords are hashed using SHA-256
- **Session Management**: Secure session handling with Streamlit
- **Role-Based Access**: Different permissions for admin and regular users
- **Database Connection Validation**: Automatic reconnection and error handling

## File Descriptions

- **app.py**: Main application with UI and routing logic
- **chatbot.py**: Natural language query processing and response generation
- **DB.py**: Database operations (CRUD) with connection pooling
- **student.py**: Student model class
- **credentials.json**: Stores admin credentials (hashed)
- **users.json**: Stores registered user credentials (hashed)

## Troubleshooting

### Database Connection Issues
If you see "Database connection is not available":
1. Verify MySQL is running
2. Check database credentials in `DB.py`
3. Ensure `student_db` database exists
4. Verify MySQL user has proper permissions

### Port Already in Use
If port 8501 is busy:
```bash
streamlit run app.py --server.port 8502
```

### Module Import Errors
Ensure all dependencies are installed:
```bash
pip install streamlit mysqlclient pandas
```

## Future Enhancements

- Integration with AI-powered chatbots (GPT, etc.)
- Advanced search filters
- Data export functionality
- Student performance tracking
- Email notifications
- Role-based permissions customization

## License

This project is created for educational purposes.

