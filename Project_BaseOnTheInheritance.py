# Base class
class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def show_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)


# Child class 1 - Manager
class Manager(Employee):
    def __init__(self, name, emp_id, team_size):
        super().__init__(name, emp_id)
        self.team_size = team_size

    def show_manager_info(self):
        print("Role: Manager")
        print("Team Size:", self.team_size)


# Child class 2 - Developer
class Developer(Employee):
    def __init__(self, name, emp_id, programming_lang):
        super().__init__(name, emp_id)
        self.programming_lang = programming_lang

    def show_developer_info(self):
        print("Role: Developer")
        print("Programming Language:", self.programming_lang)


# Child class 3 - Intern
class Intern(Employee):
    def __init__(self, name, emp_id, duration_months):
        super().__init__(name, emp_id)
        self.duration_months = duration_months

    def show_intern_info(self):
        print("Role: Intern")
        print("Duration (months):", self.duration_months)


# -------------------------------------------------------
# **LOGIC FROM IMAGE: User input and dynamic object creation**

print("Choose Employee Type:")
print("1. Manager")
print("2. Developer")
print("3. Intern")

# Get user choice for employee type
choice = int(input("Enter your choice (1-3): "))

# Get common details for all employees
name = input("Enter employee name: ")
emp_id = input("Enter employee ID: ")

employee_obj = None  # Variable to hold the created employee object

if choice == 1:
    # Manager-specific input
    team_size = int(input("Enter team size: "))
    # Create Manager object
    employee_obj = Manager(name, emp_id, team_size)
    print("\nEmployee Created Successfully!")

elif choice == 2:
    # Developer-specific input
    programming_lang = input("Enter programming language: ")
    # Create Developer object
    employee_obj = Developer(name, emp_id, programming_lang)
    print("\nEmployee Created Successfully!")

elif choice == 3:
    # Intern-specific input
    duration = int(input("Enter internship duration (months): "))
    # Create Intern object
    employee_obj = Intern(name, emp_id, duration)
    print("\nEmployee Created Successfully!")

else:
    print("\nInvalid choice. No employee object created.")

# -------------------------------------------------------
# Displaying information for the dynamically created object
if employee_obj:
    print("\n=== EMPLOYEE DETAILS ===")
    employee_obj.show_details()

    # Call the specific info method based on the object type
    if isinstance(employee_obj, Manager):
        employee_obj.show_manager_info()
    elif isinstance(employee_obj, Developer):
        employee_obj.show_developer_info()
    elif isinstance(employee_obj, Intern):
        employee_obj.show_intern_info()