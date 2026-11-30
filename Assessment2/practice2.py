import time
import datetime
import threading
import discount

# Q1. Class and constructor
class Product:
    def __init__(self,pname,pid,pprice):
        self.pname=pname
        self.pid=pid
        self.__pprice(pprice)
        self.date=datetime.date.today()

    # Q3 and Q6. Setter and exception
    def set_pprice(self,pprice):
        if pprice<0:
            raise ValueError("Enter Valid Amount:")
        self.__pprice=pprice
    # Q3. Getter
    def get_pprice(self):
        return self.__pprice

    # Q4. Discount calculation
    def calculate_discount(self):
        return discount.calculate_discount(self.get_price())

    # Q2 and Q7. Display details and date
    def display(self):
        print("Product Name: ",self.pname)
        print("Product Id: ",self.pid)
        print("Product price: ",self.get_pprice())
        print("Discount: ",self.calculate_discount())
        print("After Discount: ",self.get_pprice()-self.calculate_discount())
        print("Today Date: ",self.date)


# Q5. Container class
class Store:
    def __init__(self):
        self.products=[]
    def add_product(self,p):
        self.add_product.appen(p)
    def display(self):
        for p in self.products:
            p.display()
            print()        
# Q9. Inheritance and method overriding
class PremiumProduct(Product):
    def calculate_discount(self):
        return self.get_pprice*0.25


# Q10. Report generation
def report(self):
    print("Genratin Report....")
    time.sleep(4)
    st.display()
try:
    # First product
    name=input("Enter Product Name: ")
    id=int(input("Enter Product ID: "))
    Price=int(input("Enter Product Price: "))
    s1=Product(name,id,Price)

    # Second product
    name2=input("Enter Premium Product Name: ")
    id2=int(input("Enter Premium Product ID: "))
    Price2=int(input("Enter Premium Product Price: "))
    s2=PremiumProduct(name2,id2,Price2)

    # Q5. Store objects in container
    st=Store()
    st.add_product(s1)
    st.add_product(s2)

    # Q10. Threading
    t1=threading.Thread(target=report)
    t1.start()
    t1.join()

except ValueError as e:
    print(e)