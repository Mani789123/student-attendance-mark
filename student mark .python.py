# ==========================================
# Student Attendance Management System
# Basic Python Project
# ==========================================

students = {}

# Function to add a student
def add_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        print("Student already exists.")
        return

    name = input("Enter Student Name: ")

    students[roll] = {
        "name": name,
        "present": 0,
        "absent": 0
    }

    print("Student added successfully.\n")


# Function to mark attendance
def mark_attendance():
    if len(students) == 0:
        print("No students available.\n")
        return

    print("\nMark Attendance")
    print("----------------")

    for roll in students:
        print("Roll:", roll, "| Name:", students[roll]["name"])

        status = input("Present or Absent (P/A): ")

        if status.upper() == "P":
            students[roll]["present"] += 1
        elif status.upper() == "A":
            students[roll]["absent"] += 1
        else:
            print("Invalid input. Marked as Absent.")
            students[roll]["absent"] += 1

    print("\nAttendance recorded successfully.\n")


# Function to display all students
def display_students():
    if len(students) == 0:
        print("No student records found.\n")
        return

    print("\n==============================================")
    print("Student Attendance Report")
    print("==============================================")

    print("{:<10}{:<20}{:<10}{:<10}{:<10}".format(
        "Roll", "Name", "Present", "Absent", "Total"))

    print("-" * 60)

    for roll in students:
        present = students[roll]["present"]
        absent = students[roll]["absent"]
        total = present + absent

        print("{:<10}{:<20}{:<10}{:<10}{:<10}".format(
            roll,
            students[roll]["name"],
            present,
            absent,
            total
        ))

    print()


# Function to search student
def search_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        student = students[roll]

        total = student["present"] + student["absent"]

        if total == 0:
            percentage = 0
        else:
            percentage = (student["present"] / total) * 100

        print("\nStudent Details")
        print("----------------------")
        print("Roll Number :", roll)
        print("Name        :", student["name"])
        print("Present     :", student["present"])
        print("Absent      :", student["absent"])
        print("Attendance  : {:.2f}%".format(percentage))
        print()

    else:
        print("Student not found.\n")


# Function to delete student
def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    if roll in students:
        del students[roll]
        print("Student deleted successfully.\n")
    else:
        print("Student not found.\n")


# Function to calculate attendance percentage
def attendance_percentage():
    print("\nAttendance Percentage")
    print("-----------------------")

    if len(students) == 0:
        print("No records found.\n")
        return

    for roll in students:
        present = students[roll]["present"]
        absent = students[roll]["absent"]

        total = present + absent

        if total == 0:
            percentage = 0
        else:
            percentage = (present / total) * 100

        print(students[roll]["name"], ":", "{:.2f}%".format(percentage))

    print()


# Main Program
while True:

    print("====================================")
    print(" STUDENT ATTENDANCE MANAGEMENT")
    print("====================================")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. Display All Students")
    print("4. Search Student")
    print("5. Delete Student")
    print("6. Attendance Percentage")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        mark_attendance()

    elif choice == "3":
        display_students()

    elif choice == "4":
        search_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        attendance_percentage()

    elif choice == "7":
        print("Thank you for using the Student Attendance Management System.")
        break

    else:
        print("Invalid choice. Please try again.\n")