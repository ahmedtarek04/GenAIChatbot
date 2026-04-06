import MySQLdb
from MySQLdb import Error, cursors
from student import Student


class Database:
    def __init__(self, host="localhost", user="root", password="", database="student_db"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
        self.connect()

    # connect to MySQL database function
    def connect(self):
        try:
            self.connection = MySQLdb.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            print("Connected to MySQL database")

        except Error as e:
            self.connection = None
            print(f"Error while connecting to MySQL: {e}")

    def _ensure_connection(self):
        if self.connection:
            return True

        self.connect()
        return self.connection is not None

    # insert student function
    def insert_student(self, student: Student):
        if not self._ensure_connection():
            print("Database connection is not available")
            return False

        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT MAX(id) as max_id FROM students")
            result = cursor.fetchone()
            max_id = result[0] if result[0] is not None else 0
            next_id = max_id + 1
            query = """
                INSERT INTO students (id, name, age, grade)
                VALUES (%s, %s, %s, %s)
            """

            values = (next_id, student.name, student.age, student.grade)

            cursor.execute(query, values)
            self.connection.commit()

            print("Student added successfully")
            return True

        except Error as e:
            print(f"Error inserting student: {e}")
            return False

    # fetch all students function
    def get_all_students(self):
        if not self._ensure_connection():
            print("Database connection is not available")
            return []

        try:
            cursor = self.connection.cursor(cursors.DictCursor)
            cursor.execute("SELECT * FROM students")

            students = cursor.fetchall()
            return students

        except Error as e:
            print(f"Error fetching students: {e}")
            return []

    # fetch student by id function
    def get_student_by_id(self, student_id):
        if not self._ensure_connection():
            print("Database connection is not available")
            return None

        try:
            cursor = self.connection.cursor(cursors.DictCursor)

            query = "SELECT * FROM students WHERE id = %s"
            cursor.execute(query, (student_id,))

            return cursor.fetchone()

        except Error as e:
            print(f"Error fetching student: {e}")
            return None

    # update student function
    def update_student(self, student: Student):
        if not self._ensure_connection():
            print("Database connection is not available")
            return False

        try:
            cursor = self.connection.cursor()

            query = """
                UPDATE students
                SET name = %s, age = %s, grade = %s
                WHERE id = %s
            """

            values = (student.name, student.age, student.grade, student.student_id)

            cursor.execute(query, values)
            self.connection.commit()

            print("Student updated successfully")
            return True

        except Error as e:
            print(f"Error updating student: {e}")
            return False

    # delete student function
    def delete_student(self, student_id):
        if not self._ensure_connection():
            print("Database connection is not available")
            return False

        try:
            cursor = self.connection.cursor()

            query = "DELETE FROM students WHERE id = %s"
            cursor.execute(query, (student_id,))
            self.connection.commit()

            print("Student deleted successfully")
            return True

        except Error as e:
            print(f"Error deleting student: {e}")
            return False

    # close database connection function
    def close_connection(self):
        if self.connection:
            self.connection.close()
            self.connection = None
            print("MySQL connection closed")
