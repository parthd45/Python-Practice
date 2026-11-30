# Easy (8 Marks)
# Q1. Create a Product class with constructor. (4 Marks)
# - Product Name
# - Product ID
# - Product Price
# Q2. Create an object using runtime input and display product details. (4 Marks)
# Moderate (20 Marks)
# Q3. Implement Getter and Setter methods for product price using encapsulation. (4 Marks)

# Q4. Calculate a 15% discount on the product price using a method. (4 Marks)

# Q5. Create a Store container class to store multiple products. (4 Marks)

# Q6. Handle invalid product prices using Exception Handling. The price must not be negative. (4 Marks)

# Q7. Use the datetime module to store and display the purchase date. (4 Marks)
# Difficult (12 Marks)
# Q8. Create a discount.py module for discount calculation and import it into main.py. (4 Marks)

# Q9. Implement Product and PremiumProduct inheritance and override the discount calculation method. Premium products receive a 25% discount. (4 Marks)

# Q10. Create a thread for report generation using sleep() and join(). (4 Marks)
import time
import datetime
import threading
import discount
class Product:
    def __init__(self,pname,pid,pprice):
        self.pname=pname
        self.pid=pid
        self.set_pprice(pprice)
        self.date=datetime.date.today()
    def set_pprice(self,pprice):
        if pprice<0:
            raise ValueError("Invalid Number")
        self.__pprice=pprice
    def get_pprice(self):
        return self.__pprice
    def calculate_discount(self):
        return discount.calculate_discount(self.get_pprice())
    def display(self):
        print("Product Name:",self.pname)
        print("Product Id:",self.pid)
        print("Product Price:",self.get_pprice())
        print("Discount:",self.calculate_discount())
        print("Price After Discount:",self.get_pprice()-self.calculate_discount())
        print("Today Date:",self.date)
def report():
    print("Generating Report....") 
    time.sleep(3)
    s1.display()       
try:
    name=input("Enter Product Name: ")
    pid=int(input("Enter Product ID: "))
    price=int(input("Enter Product Price: "))
    s1=Product(name,pid,price)
    t1=threading.Thread(target=report)
    t1.start()
    t1.join()
except ValueError as e:
    print(e)   