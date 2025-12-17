# ----------------- Base Class -----------------
class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def show_basic(self):
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)


# ----------------- Manager Class -----------------
class Manager(Employee):
    def __init__(self, name, emp_id, team_size):
        super().__init__(name, emp_id)
        self.team_size = team_size

    def show_info(self):
        print("\n===== MANAGER =====")
        self.show_basic()
        print("Team Size:", self.team_size)


# ----------------- Developer Class -----------------
class Developer(Employee):
    def __init__(self, name, emp_id, prog_lang):
        super().__init__(name, emp_id)
        self.prog_lang = prog_lang

    def show_info(self):
        print("\n===== DEVELOPER =====")
        self.show_basic()
        print("Programming Language:", self.prog_lang)


# ----------------- Intern Class -----------------
class Intern(Employee):
    def __init__(self, name, emp_id, duration):
        super().__init__(name, emp_id)
        self.duration = duration

    def show_info(self):
        print("\n===== INTERN =====")
        self.show_basic()
        print("Internship Duration:", self.duration, "months")


# ----------------- MENU WITH WHILE TRUE -----------------
while True:
    print("\n--------------------------")
    print("1. Add Manager")
    print("2. Add Developer")
    print("3. Add Intern")
    print("4. Exit")
    print("--------------------------")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        name = input("Enter Manager Name: ")
        emp_id = input("Enter Employee ID: ")
        team = int(input("Enter Team Size: "))

        m = Manager(name, emp_id, team)
        m.show_info()

    elif choice == 2:
        name = input("Enter Developer Name: ")
        emp_id = input("Enter Employee ID: ")
        lang = input("Enter Programming Language: ")

        d = Developer(name, emp_id, lang)
        d.show_info()

    elif choice == 3:
        name = input("Enter Intern Name: ")
        emp_id = input("Enter Employee ID: ")
        duration = int(input("Enter Duration (months): "))

        i = Intern(name, emp_id, duration)
        i.show_info()

    elif choice == 4:
        print("Exiting Program... Thank you!")
        break

    else:
        print("Invalid Choice! Please enter a number between 1 and 4.")