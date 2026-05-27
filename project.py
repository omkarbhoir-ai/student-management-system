students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    
    m1 = int(input("Enter marks of subject 1: "))
    m2 = int(input("Enter marks of subject 2: "))
    m3 = int(input("Enter marks of subject 3: "))

    total = m1 + m2 + m3
    percentage = total / 3

    if percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "Fail"

    student = {
        "name": name,
        "roll_no": roll_no,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if len(students) == 0:
        print("No student records found.\n")
        return

    for s in students:
        print("\n----------------------")
        print("Name:", s["name"])
        print("Roll No:", s["roll_no"])
        print("Total Marks:", s["total"])
        print("Percentage:", s["percentage"])
        print("Grade:", s["grade"])
        print("----------------------")


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")