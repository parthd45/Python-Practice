import threading

class Order:
    def __init__(self, oid, name, quantity, stock):
        self.oid = oid
        self.name = name
        self.quantity = quantity
        self.stock = stock

    # Place order
    def place_order(self):
        print("Order Placed Successfully")

    # Update stock
    def update_stock(self):
        self.stock = self.stock - self.quantity
        print("Stock Updated Successfully")

    # Display order
    def display_order(self):
        print("Order ID:", self.oid)
        print("Product Name:", self.name)
        print("Quantity:", self.quantity)
        print("Updated Stock:", self.stock)


try:
    oid = int(input("Enter Order ID: "))
    name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    # Exception handling
    if oid <= 0:
        raise ValueError("Invalid Order ID")

    if quantity <= 0:
        raise ValueError("Invalid Quantity")

    if quantity > stock:
        raise ValueError("Insufficient Stock")

    o = Order(oid, name, quantity, stock)

    # Creating threads
    t1 = threading.Thread(target=o.place_order)
    t2 = threading.Thread(target=o.update_stock)

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    o.display_order()

except ValueError as e:
    print("Error:", e)