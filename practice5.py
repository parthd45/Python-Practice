class Student:

    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno
        self.courses = []
        self.assignments = []

    # Add a new course
    def add_course(self, course):
        self.courses.append(course)
        print("Course added successfully")

    # Add a new assignment
    def add_assignment(self, assignment):
        self.assignments.append(assignment)
        print("Assignment added successfully")

    # Complete an assignment
    def complete_assignment(self, assignment):
        if assignment in self.assignments:
            self.assignments.remove(assignment)
            print("Assignment completed")
        else:
            print("Assignment not found")

    # Display student dashboard
    def display(self):
        print("\n----- Student Dashboard -----")
        print("Name:", self.name)
        print("Roll Number:", self.rollno)

        print("\nTotal Courses:", len(self.courses))

        for course in self.courses:
            print("-", course)

        print("\nPending Assignments:", len(self.assignments))

        for assignment in self.assignments:
            print("-", assignment)


# Main Program
name = input("Enter student name: ")
rollno = input("Enter roll number: ")

s1 = Student(name, rollno)

while True:

    print("\n----- Student Portal -----")
    print("1. Add Course")
    print("2. Add Assignment")
    print("3. Complete Assignment")
    print("4. Display Dashboard")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            course = input("Enter course name: ")
            s1.add_course(course)

        elif choice == 2:
            assignment = input("Enter assignment name: ")
            s1.add_assignment(assignment)

        elif choice == 3:
            assignment = input("Enter assignment name: ")
            s1.complete_assignment(assignment)

        elif choice == 4:
            s1.display()

        elif choice == 5:
            print("Thank you!")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter a valid number")