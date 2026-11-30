# Easy (8 Marks)
# Q1. Create an Employee class with constructor. (4 Marks)
# - Employee Name
# - Employee ID
# - Employee Salary
# Q2. Create an object using runtime input and display employee details. (4 Marks)
# Moderate (20 Marks)
# Q3. Implement Getter and Setter methods for salary using encapsulation. Allow the user to update the salary. (4 Marks)

# Q4. Calculate a 10% bonus on employee salary using a method. (4 Marks)

# Q5. Create a Department container class to store multiple employees. (4 Marks)

# Q6. Handle invalid salary using Exception Handling. Salary must not be negative. (4 Marks)

# Q7. Use the datetime module to store and display the employee joining date. (4 Marks)
# Difficult (12 Marks)
# Q8. Create a bonus.py module for bonus calculation and import it into main.py. (4 Marks)

# Q9. Implement Employee and SeniorEmployee inheritance and override the bonus calculation method. Senior employees receive a 20% bonus. (4 Marks)

# # Q10. Create a thread for report generation using sleep() and join(). (4 Marks)
import time
import datetime
import bonus
import threading
class Employee:
    def __init__(self,ename,eid,salary):
        self.ename=ename
        self.eid=eid
        self.set_salary(salary)
        self.date=datetime.date.today()
    def set_salary(self,salary):
        if salary<0:
            raise ValueError("Invalid Number")
        self.__salary=salary
    def get_salary(self):
        return self.__salary
    def calculate_bonus(self):
        return bonus.calculate_bonus(self.get_salary())
    def display(self):
        print("Name: ",self.ename)
        print("Eid: ",self.eid)
        print("Salary: ",self.get_salary())
        print("Bonnus: ",self.calculate_bonus())
        print("Today Date: ",self.date)
        print("Total Amount: ",self.get_salary()+self.calculate_bonus())
def report():
    print("Genrating Report.......")
    time.sleep(3)
    s1.display()
try:
    name=input("Enter Your Name:")
    eid=int(input("Enter your id:"))
    salary=int(input("Enter your salary"))
    s1 = Employee(name,eid,salary)
    new_salary=int(input("Enter Updated Salary: "))
    s1.set_salary(new_salary)
    t1 = threading.Thread(target=report)
    t1.start()
    t1.join()
except ValueError as e:
    print(e)    