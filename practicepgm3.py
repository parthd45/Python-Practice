from abc import ABC, abstractmethod
from datetime import datetime


# Parent Class
class Student(ABC):

    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.__marks = marks
        self.date = datetime.now()

    # Getter Method
    def get_marks(self):
        return self.__marks

    # Setter Method
    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Invalid marks")
        self.__marks = marks

    # Display Method
    def display(self):
        print("Roll Number:", self.roll)
        print("Name:", self.name)
        print("Marks:", self.get_marks())
        print("Admission Date:", self.date.strftime("%d-%m-%Y"))

    # Abstract Method
    @abstractmethod
    def calculate_grade(self):
        pass


# Inheritance
class Undergraduate(Student):

    # Polymorphism
    def calculate_grade(self):
        marks = self.get_marks()

        if marks >= 75:
            return "A"
        elif marks >= 60:
            return "B"
        elif marks >= 40:
            return "C"
        else:
            return "Fail"


# Inheritance
class Postgraduate(Student):

    # Polymorphism
    def calculate_grade(self):
        marks = self.get_marks()

        if marks >= 80:
            return "A"
        elif marks >= 65:
            return "B"
        elif marks >= 50:
            return "C"
        else:
            return "Fail"


# Student Management Class
class College:

    def __init__(self):
        self.students = []

    # Add Student
    def add_student(self):

        roll = int(input("Enter roll number: "))

        for s in self.students:
            if s.roll == roll:
                print("Roll number already exists")
                return

        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))

        if name == "":
            raise ValueError("Name cannot be empty")

        if marks < 0 or marks > 100:
            raise ValueError("Invalid marks")

        print("1. Undergraduate")
        print("2. Postgraduate")

        choice = int(input("Enter student type: "))

        if choice == 1:
            s = Undergraduate(roll, name, marks)

        elif choice == 2:
            s = Postgraduate(roll, name, marks)

        else:
            print("Invalid choice")
            return

        self.students.append(s)
        print("Student added successfully")


    # Display All Students
    def display_students(self):

        if len(self.students) == 0:
            print("No students available")
            return

        for s in self.students:
            print("---------------------------")
            s.display()
            print("Grade:", s.calculate_grade())


    # Search Student
    def search_student(self):

        roll = int(input("Enter roll number: "))

        for s in self.students:
            if s.roll == roll:
                s.display()
                print("Grade:", s.calculate_grade())
                return

        print("Student not found")


    # Update Student Marks
    def update_student(self):

        roll = int(input("Enter roll number: "))

        for s in self.students:

            if s.roll == roll:
                marks = float(input("Enter new marks: "))
                s.set_marks(marks)
                print("Marks updated successfully")
                return

        print("Student not found")


    # Delete Student
    def delete_student(self):

        roll = int(input("Enter roll number: "))

        for s in self.students:

            if s.roll == roll:
                self.students.remove(s)
                print("Student deleted successfully")
                return

        print("Student not found")


    # Count Students
    def count_students(self):

        print("Total Students:", len(self.students))


    # Find Topper
    def find_topper(self):

        if len(self.students) == 0:
            print("No students available")
            return

        topper = self.students[0]

        for s in self.students:

            if s.get_marks() > topper.get_marks():
                topper = s

        print("College Topper")
        topper.display()
        print("Grade:", topper.calculate_grade())


    # Calculate Average Marks
    def average_marks(self):

        if len(self.students) == 0:
            print("No students available")
            return

        total = 0

        for s in self.students:
            total = total + s.get_marks()

        average = total / len(self.students)

        print("Average Marks:", round(average, 2))


    # Display Passed and Failed Students
    def result_report(self):

        passed = 0
        failed = 0

        for s in self.students:

            if s.calculate_grade() == "Fail":
                failed = failed + 1
            else:
                passed = passed + 1

        print("Total Students:", len(self.students))
        print("Passed Students:", passed)
        print("Failed Students:", failed)


# Object Creation
college = College()


# Menu Driven Program
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Count Students")
    print("7. Find Topper")
    print("8. Calculate Average Marks")
    print("9. Result Report")
    print("10. Exit")

    try:

        choice = int(input("Enter your choice: "))

        if choice == 1:
            college.add_student()

        elif choice == 2:
            college.display_students()

        elif choice == 3:
            college.search_student()

        elif choice == 4:
            college.update_student()

        elif choice == 5:
            college.delete_student()

        elif choice == 6:
            college.count_students()

        elif choice == 7:
            college.find_topper()

        elif choice == 8:
            college.average_marks()

        elif choice == 9:
            college.result_report()

        elif choice == 10:
            print("Thank you!")
            break

        else:
            print("Invalid choice")

    except ValueError as e:
        print("Error:", e)