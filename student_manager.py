import json
import os
import csv
from datetime import datetime
from student import Student, Teacher
from decorators import (
    log_operations,
    admin_required,
    limit_attempts,
    execution_time
)
from exceptions import (
    StudentAlreadyExistsError,
    StudentNotFoundError,
    InvalidMarksError,
    InvalidAgeError
)

class StudentManager:
    def __init__(self):
        self.students = []
        self.teachers = []
        self.is_admin = False
        self.file_valid = True
        self.load_students()

    # Load students from JSON
    def load_students(self):
        if not os.path.exists("students.json"):
            try:
                with open("students.json", "w") as file:
                    json.dump([], file)
            except OSError as e:
                self.file_valid = False
                print("File creation error:", e)
                return
        try:
            with open("students.json", "r") as file:
                data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Invalid JSON structure.")
            loaded_students = []
            existing_ids = set()
            for record in data:
                if not isinstance(record, dict):
                    raise ValueError("Invalid student record.")
                student_id = record["student_id"]
                name = record["name"]
                age = record["age"]
                course = record["course"]
                marks = record["marks"]
                if type(student_id) is not int:
                    raise ValueError("Student ID must be an integer.")
                if student_id in existing_ids:
                    raise ValueError("Duplicate student ID in file.")
                if not isinstance(name, str) or not name.strip():
                    raise ValueError("Invalid student name.")
                if type(age) is not int or age <= 0:
                    raise ValueError("Invalid student age.")
                if not isinstance(course, str) or not course.strip():
                    raise ValueError("Invalid course.")
                if (
                    isinstance(marks, bool)
                    or not isinstance(marks, (int, float))
                    or not 0 <= marks <= 100
                ):
                    raise ValueError("Invalid marks.")
                existing_ids.add(student_id)
                student = Student(
                    student_id, name, age, course, float(marks)
                )
                loaded_students.append(student)
            self.students = loaded_students
            print("Student records loaded successfully.")
        except json.JSONDecodeError:
            self.file_valid = False
            print("Error: JSON file is corrupted.")
        except (OSError, KeyError, TypeError, ValueError) as e:
            self.file_valid = False
            print("Error loading student records:", e)

    # Save students to JSON
    def save_students(self):
        if not self.file_valid:
            print("Cannot save because the existing JSON file is invalid.")
            return False
        temp_file = "students_temp.json"
        try:
            data = []
            for student in self.students:
                data.append(student.to_dict())
            with open(temp_file, "w") as file:
                json.dump(data, file, indent=4)
            os.replace(temp_file, "students.json")
            return True
        except OSError as e:
            print("File saving error:", e)
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except OSError:
                pass
            return False

    # Save login history
    def save_login_history(self, username, status):
        try:
            with open("login_history.log", "a") as file:
                file.write(
                    f"{datetime.now()} | "
                    f"Username: {username} | "
                    f"Status: {status}\n"
                )
        except OSError:
            print("Unable to save login history.")

    # Admin login
    @log_operations
    @limit_attempts(3)
    def admin_login(self):
        username = input("Enter username: ")
        password = input("Enter password: ")
        if username == "admin" and password == "admin123":
            self.is_admin = True
            print("Admin login successful!")
            self.save_login_history(username, "SUCCESS")
        else:
            print("Invalid username or password.")
            self.save_login_history(username, "FAILED")

    # Add student
    @log_operations
    @execution_time
    @admin_required
    def add_student(self):
        try:
            student_id = int(input("Enter student ID: "))
            for student in self.students:
                if student.student_id == student_id:
                    raise StudentAlreadyExistsError(
                        "Student ID already exists."
                    )
            name = input("Enter name: ").strip()
            if not name:
                print("Name cannot be empty.")
                return
            age = int(input("Enter age: "))
            if age <= 0:
                raise InvalidAgeError("Age must be positive.")
            course = input("Enter course: ").strip()
            if not course:
                print("Course cannot be empty.")
                return
            marks = float(input("Enter marks: "))
            if not 0 <= marks <= 100:
                raise InvalidMarksError(
                    "Marks must be between 0 and 100."
                )
            student = Student(
                student_id, name, age, course, marks
            )
            self.students.append(student)
            if self.save_students():
                print("Student added successfully!")
            else:
                self.students.remove(student)
                print("Student was not added because saving failed.")
        except ValueError:
            print("Invalid input! Enter the correct data type.")
        except (
            StudentAlreadyExistsError,
            InvalidMarksError,
            InvalidAgeError
        ) as e:
            print(e)

    # View all students
    @log_operations
    @execution_time
    def view_students(self):
        if not self.students:
            print("No student records found.")
            return
        for student in self.students:
            student.display_details()

    # Search student
    @log_operations
    @execution_time
    def search_student(self):
        try:
            student_id = int(input("Enter student ID to search: "))
            for student in self.students:
                if student.student_id == student_id:
                    student.display_details()
                    return
            raise StudentNotFoundError("Student not found.")
        except ValueError:
            print("Student ID must be an integer.")
        except StudentNotFoundError as e:
            print(e)

    # Update student
    @log_operations
    @execution_time
    @admin_required
    def update_student(self):
        try:
            student_id = int(input("Enter student ID to update: "))
            for student in self.students:
                if student.student_id == student_id:
                    name = input("Enter new name: ").strip()
                    if not name:
                        print("Name cannot be empty.")
                        return
                    age = int(input("Enter new age: "))
                    if age <= 0:
                        raise InvalidAgeError("Age must be positive.")
                    course = input("Enter new course: ").strip()
                    if not course:
                        print("Course cannot be empty.")
                        return
                    marks = float(input("Enter new marks: "))
                    if not 0 <= marks <= 100:
                        raise InvalidMarksError(
                            "Marks must be between 0 and 100."
                        )
                    old_details = student.to_dict()
                    student.update_details(
                        name, age, course, marks
                    )
                    if self.save_students():
                        print("Student updated successfully!")
                    else:
                        student.update_details(
                            old_details["name"],
                            old_details["age"],
                            old_details["course"],
                            old_details["marks"]
                        )
                        print("Update failed. Old details restored.")
                    return
            raise StudentNotFoundError("Student not found.")
        except ValueError:
            print("Invalid input!")
        except (
            StudentNotFoundError,
            InvalidMarksError,
            InvalidAgeError
        ) as e:
            print(e)

    # Delete student
    @log_operations
    @execution_time
    @admin_required
    def delete_student(self):
        try:
            student_id = int(input("Enter student ID to delete: "))
            for student in self.students:
                if student.student_id == student_id:
                    self.students.remove(student)
                    if self.save_students():
                        print("Student deleted successfully!")
                    else:
                        self.students.append(student)
                        print("Delete failed. Record restored.")
                    return
            raise StudentNotFoundError("Student not found.")
        except ValueError:
            print("Student ID must be an integer.")
        except StudentNotFoundError as e:
            print(e)

    # Calculate average marks
    @log_operations
    @execution_time
    def calculate_average(self):
        if not self.students:
            print("No student records available.")
            return
        total = 0
        for student in self.students:
            total += student.marks
        average = total / len(self.students)
        print("Average Marks:", round(average, 2))

    # Export students to CSV
    @log_operations
    @execution_time
    @admin_required
    def export_csv(self):
        try:
            with open("students.csv", "w", newline="") as file:
                fieldnames = [
                    "student_id",
                    "name",
                    "age",
                    "course",
                    "marks"
                ]
                writer = csv.DictWriter(
                    file, fieldnames=fieldnames
                )
                writer.writeheader()
                for student in self.students:
                    writer.writerow(student.to_dict())
            print("Students exported to students.csv successfully!")
        except OSError as e:
            print("CSV export error:", e)

    # Add teacher
    @log_operations
    @execution_time
    @admin_required
    def add_teacher(self):
        try:
            teacher_id = int(input("Enter teacher ID: "))
            name = input("Enter teacher name: ").strip()
            if not name:
                print("Name cannot be empty.")
                return
            age = int(input("Enter age: "))
            if age <= 0:
                raise InvalidAgeError("Age must be positive.")
            course = input("Enter course: ").strip()
            if not course:
                print("Course cannot be empty.")
                return
            subject = input("Enter subject: ").strip()
            if not subject:
                print("Subject cannot be empty.")
                return
            salary = float(input("Enter salary: "))
            if salary < 0:
                print("Salary cannot be negative.")
                return
            teacher = Teacher(
                teacher_id, name, age, course, subject, salary
            )
            self.teachers.append(teacher)
            print("Teacher added successfully!")
        except ValueError:
            print("Invalid input!")
        except InvalidAgeError as e:
            print(e)

    # View teachers
    @log_operations
    @execution_time
    def view_teachers(self):
        if not self.teachers:
            print("No teacher records found.")
            return
        for teacher in self.teachers:
            teacher.display_details()