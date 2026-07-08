students = []
print ("—"*20 + "Student Profile" + "—"*20)
def create_profile():
    name = input("Enter student's name: ").strip()
    age = input("Enter student's age: ").strip()
    roll_no = input("Enter student's roll number: ").strip()
    year = input("Enter student's year: ").strip()
    branch = input("Enter student's branch: ").strip()
    career_goal = input("Enter student's career goal: ").strip()

    if name == "" or age == "" or roll_no == "" or year == "" or branch == "" or career_goal == "":
        print("Error: All fields are required. Please try again.")
        return
    
    student = {
        "name": name,
        "age": age,
        "roll_no": roll_no,
        "year": year,
        "branch": branch,
        "career_goal": career_goal
    }
    students.append(student)
    print("\n 🎊 Student profile created successfully! 🎊")

def view_profiles():
    if not students:
        print("\nNo student profiles found.")
        return
    print("\nStudent Profiles:")
    for i, student in enumerate(students, start=1):
        print(f"\nProfile {i}:")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Roll Number: {student['roll_no']}")
        print(f"Year: {student['year']}")
        print(f"Branch: {student['branch']}")
        print(f"Career Goal: {student['career_goal']}")

# Main Menu
while True:
    print("\n" + "—"*20 + "Menu" + "—"*20)
    print("1. Create Student Profile")
    print("2. View Student Profiles")
    print("3. Exit")
    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        create_profile()
    elif choice == "2":
        view_profiles()
    elif choice == "3":
        print("Exiting the program. Goodbye! 👋")
        break
    else:
        print("Invalid choice 😡 . Please enter a number between 1 and 3.")