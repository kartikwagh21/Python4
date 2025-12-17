class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id
        self.attendance = 0     # total present days

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"ID: {self.emp_id}")
        print(f"Days Present: {self.attendance}")
        print()

    def mark_present(self):
        self.attendance += 1
        print(f"{self.name} marked present. Total Days Present = {self.attendance}")


# Creating Employees
e1 = Employee("Vaishnavi", 101)
e2 = Employee("Kunwar", 102)
e3 = Employee("Aditya", 103)

# Marking attendance
e1.mark_present()
e2.mark_present()
e3.mark_present()

# Final Report
print("\n===== FINAL ATTENDANCE REPORT =====")
e1.show_details()
e2.show_details()
e3.show_details()