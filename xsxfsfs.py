"""
Student Grade Management System
Educational Example Program

Concepts demonstrated:
- Classes and Objects
- Functions
- Lists and Dictionaries
- Loops
- Conditionals
- File Handling
- Error Handling
"""

import json
import statistics

# -----------------------------
# Student Class
# -----------------------------

class Student:

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
            print("Grade added successfully.")
        else:
            print("Invalid grade. Must be between 0 and 100.")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def highest(self):
        if not self.grades:
            return 0
        return max(self.grades)

    def lowest(self):
        if not self.grades:
            return 0
        return min(self.grades)

    def display(self):
        print("\nStudent Information")
        print("-------------------")
        print("Name:", self.name)
        print("ID:", self.student_id)
        print("Grades:", self.grades)
        print("Average:", round(self.average(), 2))
        print("Highest:", self.highest())
        print("Lowest:", self.lowest())


# -----------------------------
# File Handling
# -----------------------------

def save_students(students):

    data = {}

    for sid, student in students.items():
        data[sid] = {
            "name": student.name,
            "grades": student.grades
        }

    with open("students.json", "w") as file:
        json.dump(data, file)

    print("Data saved successfully.")


def load_students():

    students = {}

    try:
        with open("students.json", "r") as file:
            data = json.load(file)

            for sid, info in data.items():
                student = Student(info["name"], sid)
                student.grades = info["grades"]
                students[sid] = student

    except FileNotFoundError:
        print("No previous data found. Starting fresh.")

    return students


# -----------------------------
# Statistics Functions
# -----------------------------

def class_statistics(students):

    all_grades = []

    for student in students.values():
        all_grades.extend(student.grades)

    if not all_grades:
        print("No grades available.")
        return

    print("\nClass Statistics")
    print("----------------")
    print("Average:", round(statistics.mean(all_grades), 2))
    print("Median:", statistics.median(all_grades))
    print("Highest:", max(all_grades))
    print("Lowest:", min(all_grades))


# -----------------------------
# Menu System
# -----------------------------

def show_menu():

    print("\n====== Student Manager ======")
    print("1. Add Student")
    print("2. Add Grade")
    print("3. View Student")
    print("4. Class Statistics")
    print("5. Save Data")
    print("6. Exit")


# -----------------------------
# Main Program
# -----------------------------

def main():

    students = load_students()

    while True:

        show_menu()

        choice = input("Enter choice: ")

        if choice == "1":

            name = input("Student name: ")
            sid = input("Student ID: ")

            if sid in students:
                print("Student already exists.")
            else:
                students[sid] = Student(name, sid)
                print("Student added.")

        elif choice == "2":

            sid = input("Student ID: ")

            if sid not in students:
                print("Student not found.")
                continue

            try:
                grade = float(input("Enter grade: "))
                students[sid].add_grade(grade)

            except ValueError:
                print("Invalid number.")

        elif choice == "3":

            sid = input("Student ID: ")

            if sid in students:
                students[sid].display()
            else:
                print("Student not found.")

        elif choice == "4":

            class_statistics(students)

        elif choice == "5":

            save_students(students)

        elif choice == "6":

            save_students(students)
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")


# -----------------------------
# Run Program
# -----------------------------

if __name__ == "__main__":
    main()