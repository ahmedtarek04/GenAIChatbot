import re
from collections import Counter


class Chatbot:
    def __init__(self, database):
        self.db = database
    # get response function
    def get_response(self, user_input):
        text = (user_input or "").strip().lower()

        if not text:
            return "Please type a question. Type 'help' to see supported queries."

        students = self.db.get_all_students()

        if "help" in text or "commands" in text or "queries" in text:
            return self._help_message()

        if any(word in text for word in ["hello", "hi", "hey"]):
            return "Hello! I can answer student data queries. Type 'help' to see examples."

        if any(phrase in text for phrase in ["all students", "show students", "list students", "show all"]):
            return self._list_students(students)

        if any(phrase in text for phrase in ["count", "total students", "how many students"]):
            return f"Total students: {len(students)}"

        if "average age" in text or "avg age" in text:
            return self._average_age(students)

        if "oldest" in text:
            return self._oldest_students(students)

        if "youngest" in text:
            return self._youngest_students(students)

        if "grade distribution" in text or "grades distribution" in text or "grade summary" in text:
            return self._grade_distribution(students)

        if "find id" in text or "student id" in text or "by id" in text:
            return self._student_by_id(students, text)

        if "name" in text and ("find" in text or "search" in text or "contains" in text):
            return self._students_by_name(students, text)

        if "grade" in text:
            return self._students_by_grade(students, text)

        if "age" in text:
            return self._students_by_age(students, text)

        return "Sorry, I don't understand your question. Type 'help' for examples."
    
    #response functions based on query type

    #All student listing function
    def _list_students(self, students):
        if not students:
            return "No students found."

        response = ""
        for student in students:
            response += f"{student['id']} - {student['name']} ({student['age']} years) Grade: {student['grade']}\n"
        return response
    
    #average age function
    def _average_age(self, students):
        if not students:
            return "No students found."

        avg = sum(student["age"] for student in students) / len(students)
        return f"Average age: {avg:.2f}"
    
    #oldest students function
    def _oldest_students(self, students):
        if not students:
            return "No students found."

        max_age = max(student["age"] for student in students)
        oldest = [student for student in students if student["age"] == max_age]
        names = ", ".join(student["name"] for student in oldest)
        return f"Oldest age: {max_age}. Student(s): {names}"
    
    #youngest students function
    def _youngest_students(self, students):
        if not students:
            return "No students found."

        min_age = min(student["age"] for student in students)
        youngest = [student for student in students if student["age"] == min_age]
        names = ", ".join(student["name"] for student in youngest)
        return f"Youngest age: {min_age}. Student(s): {names}"
    
    #grade distribution function
    def _grade_distribution(self, students):
        if not students:
            return "No students found."

        counts = Counter(student["grade"].strip().upper() for student in students)
        parts = [f"{grade}: {count}" for grade, count in sorted(counts.items())]
        return "Grade distribution -> " + " | ".join(parts)
    
    #students by grade function
    def _students_by_grade(self, students, text):
        if not students:
            return "No students found."

        match = re.search(r"grade\s+([a-zA-Z0-9+-]+)", text)
        if not match:
            return "Please specify a grade, e.g. 'students in grade A'."

        target_grade = match.group(1).upper()
        filtered = [student for student in students if str(student["grade"]).strip().upper() == target_grade]

        if not filtered:
            return f"No students found in grade {target_grade}."

        response = f"Students in grade {target_grade} ({len(filtered)}):\n"
        for student in filtered:
            response += f"{student['id']} - {student['name']} ({student['age']} years) Grade: {student['grade']}\n"
        return response
    
    #students by age function
    def _students_by_age(self, students, text):
        if not students:
            return "No students found."

        match = re.search(r"(\d+)", text)
        if not match:
            return "Please provide an age, e.g. 'students age 20'."

        target_age = int(match.group(1))
        filtered = [student for student in students if int(student["age"]) == target_age]

        if not filtered:
            return f"No students found with age {target_age}."

        response = f"Students with age {target_age} ({len(filtered)}):\n"
        for student in filtered:
            response += f"{student['id']} - {student['name']} ({student['age']} years) Grade: {student['grade']}\n"
        return response
    
    #student by id function
    def _student_by_id(self, students, text):
        if not students:
            return "No students found."

        match = re.search(r"(\d+)", text)
        if not match:
            return "Please provide an ID, e.g. 'find id 3'."

        target_id = int(match.group(1))
        student = next((item for item in students if int(item["id"]) == target_id), None)

        if not student:
            return f"No student found with ID {target_id}."

        return f"Found: {student['id']} - {student['name']} ({student['age']} years) Grade: {student['grade']}"
    
    #students by name function
    def _students_by_name(self, students, text):
        if not students:
            return "No students found."

        patterns = [r"name\s+(.+)", r"contains\s+(.+)"]
        term = None
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                term = match.group(1).strip()
                break

        if not term:
            return "Please provide a name term, e.g. 'search name ahmed'."

        filtered = [student for student in students if term in student["name"].lower()]
        if not filtered:
            return f"No students found matching '{term}'."

        response = f"Students matching '{term}' ({len(filtered)}):\n"
        for student in filtered:
            response += f"{student['id']} - {student['name']} ({student['age']} years) Grade: {student['grade']}\n"
        return response
    
    #help message function
    def _help_message(self):
        return (
            "Try these queries:\n"
            "- show all students\n"
            "- total students\n"
            "- average age\n"
            "- oldest\n"
            "- youngest\n"
            "- grade distribution\n"
            "- students in grade A\n"
            "- students age 20\n"
            "- find id 3\n"
            "- search name ahmed"
        )