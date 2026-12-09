
import threading
import time

class Patient:
    def __init__(self, pid, name, disease):
        self.pid = pid
        self.name = name
        self.disease = disease

    # Registration method
    def registration(self):
        print("\nPatient Registration")
        print("Patient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Disease Name:", self.disease)
        time.sleep(2)
        print("Registration Completed")

    # Consultation method
    def consultation(self):
        print("\nConsultation Started")
        time.sleep(2)
        print("Consultation Completed")


try:
    pid = int(input("Enter Patient ID: "))
    name = input("Enter Patient Name: ")
    disease = input("Enter Disease Name: ")

    # Exception handling
    if name.strip() == "":
        raise ValueError("Patient Name cannot be empty")

    if disease.strip() == "":
        raise ValueError("Disease Name cannot be empty")

    p = Patient(pid, name, disease)

    # Creating threads
    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    # Registration thread
    t1.start()
    t1.join()

    # Consultation thread
    t2.start()
    t2.join()

except ValueError as e:
    print("Invalid Input:", e)
