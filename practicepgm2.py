# Abstraction
from abc import ABC, abstractmethod

# Parent Class
class Employee(ABC):

    # Constructor
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    # Encapsulation - Getter
    def get_salary(self):
        return self.__salary

    # Encapsulation - Setter
    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary")

    def display(self):
        print("Employee Name:", self.name)
        print("Salary:", self.get_salary())

    @abstractmethod
    def bonus(self):
        pass


# Inheritance
class JuniorEmployee(Employee):

    # Polymorphism
    def bonus(self):
        return self.get_salary() * 0.10


class SeniorEmployee(Employee):

    # Polymorphism
    def bonus(self):
        return self.get_salary() * 0.20


# Runtime Input
name = input("Enter employee name: ")
salary = float(input("Enter salary: "))

print("1. Junior Employee")
print("2. Senior Employee")

choice = int(input("Enter choice: "))

# Object Creation
if choice == 1:
    emp = JuniorEmployee(name, salary)
elif choice == 2:
    emp = SeniorEmployee(name, salary)
else:
    print("Invalid choice")
    exit()

# Display Details
emp.display()
print("Bonus:", emp.bonus())
print("Total Salary:", emp.get_salary() + emp.bonus())