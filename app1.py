class Student:
    def __init__(self, name, age, roll_no, branch, year, career_goal):
        self.name = name
        self.age = age
        self.roll_no = roll_no
        self.branch = branch
        self.year = year
        self.career_goal = career_goal
        self.tasks = []

    def display_profile(self):
        print("\n" + "—" * 20 + " Student Profile " + "—" * 20)
        print(f"Name         : {self.name}")
        print(f"Age          : {self.age}")
        print(f"Roll Number  : {self.roll_no}")
        print(f"Branch       : {self.branch}")
        print(f"Year         : {self.year}")
        print(f"Career Goal  : {self.career_goal}")

    def add_task(self, task):
        self.tasks.append(task)
        print("Task added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks assigned.")
            return

        print(f"\nTasks of {self.name}:")
        for i, task in enumerate(self.tasks, start=1):
            print(f"{i}. {task}")


class StudentProfileManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_all_profiles(self):
        if not self.students:
            print("No student profiles found.")
            return

        for student in self.students:
            student.display_profile()

    def get_student_by_roll_no(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student
        return None

    def assign_task(self, roll_no, task):
        student = self.get_student_by_roll_no(roll_no)

        if student:
            student.add_task(task)
        else:
            print("Student not found!")

    def show_student_tasks(self, roll_no):
        student = self.get_student_by_roll_no(roll_no)

        if student:
            student.view_tasks()
        else:
            print("Student not found!")


manager = StudentProfileManager()

while True:
    print("\n" + "=" * 15 + " Student Task Manager " + "=" * 15)
    print("1. Create Student Profile")
    print("2. View All Student Profiles")
    print("3. Assign Task")
    print("4. View Student Tasks")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nEnter Student Details")

        name = input("Name: ")
        age = input("Age: ")
        roll_no = input("Roll Number: ")
        branch = input("Branch: ")
        year = input("Year: ")
        career_goal = input("Career Goal: ")

        if "" in [name, age, roll_no, branch, year, career_goal]:
            print("All fields are required!")
            continue

        student = Student(name, age, roll_no, branch, year, career_goal)
        manager.add_student(student)
        print("🎊 Student Profile Created Successfully! 🎊")

    elif choice == "2":
        manager.display_all_profiles()

    elif choice == "3":
        roll_no = input("Enter Roll Number: ")
        task = input("Enter Task: ")

        if task.strip() == "":
            print("Task cannot be empty!")
        else:
            manager.assign_task(roll_no, task)

    elif choice == "4":
        roll_no = input("Enter Roll Number: ")
        manager.show_student_tasks(roll_no)

    elif choice == "5":
        print("Thank you! Exiting... 👋")
        break

    else:
        print("Invalid choice! Please enter 1-5. ❌😡")