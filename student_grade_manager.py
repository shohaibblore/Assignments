
import csv
import os

# ==========================================
#       STUDENT GRADE MANAGER
# ==========================================

FILE_NAME = "students.csv"

SUBJECTS = [
    "Python",
    "Mathematics",
    "English",
    "Science",
    "Computer"
]


# ==========================================
# FUNCTION 1: Calculate Grade
# ==========================================

def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# ==========================================
# FUNCTION 2: Calculate Performance
# ==========================================

def calculate_performance(grade):

    if grade == "A+":
        return "Excellent!"
    elif grade == "A":
        return "Very Good!"
    elif grade == "B":
        return "Good!"
    elif grade == "C":
        return "Average"
    elif grade == "D":
        return "Needs Improvement"
    else:
        return "Failed"


# ==========================================
# FUNCTION 3: Load Student Records
# ==========================================

def load_students():

    students = []

    if os.path.exists(FILE_NAME):

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                student = {
                    "id": row["id"],
                    "name": row["name"],
                    "marks": [
                        float(row[subject])
                        for subject in SUBJECTS
                    ]
                }

                students.append(student)

    return students


# ==========================================
# FUNCTION 4: Save Student Records
# ==========================================

def save_students(students):

    with open(FILE_NAME, "w", newline="") as file:

        fieldnames = ["id", "name"] + SUBJECTS

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for student in students:

            row = {
                "id": student["id"],
                "name": student["name"]
            }

            for i, subject in enumerate(SUBJECTS):
                row[subject] = student["marks"][i]

            writer.writerow(row)


# ==========================================
# FUNCTION 5: Add Student
# ==========================================

def add_student(students):

    print("\n========== ADD STUDENT ==========")

    student_id = input("Enter Student ID: ").strip()

    # Check duplicate ID

    for student in students:

        if student["id"] == student_id:
            print("Error: Student ID already exists!")
            return

    student_name = input("Enter Student Name: ").strip()

    if not student_name:
        print("Error: Student name cannot be empty!")
        return

    marks = []

    for subject in SUBJECTS:

        while True:

            try:

                mark = float(
                    input(f"Enter marks for {subject}: ")
                )

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break

                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    student = {
        "id": student_id,
        "name": student_name,
        "marks": marks
    }

    students.append(student)

    save_students(students)

    print("\nStudent added successfully!")


# ==========================================
# FUNCTION 6: Display Student Details
# ==========================================

def display_student(student):

    total = sum(student["marks"])

    average = total / len(SUBJECTS)

    grade = calculate_grade(average)

    performance = calculate_performance(grade)

    print("\n====================================")
    print("           STUDENT REPORT")
    print("====================================")

    print("Student ID   :", student["id"])
    print("Student Name :", student["name"])

    print("\nSubject-wise Marks:")

    for i, subject in enumerate(SUBJECTS):

        print(f"{subject:<15}: {student['marks'][i]}")

    print("------------------------------------")

    print(f"Total Marks  : {total} / 500")

    print(f"Average      : {average:.2f}")

    print(f"Grade        : {grade}")

    print(f"Performance  : {performance}")

    print("====================================")


# ==========================================
# FUNCTION 7: Search Student
# ==========================================

def search_student(students):

    print("\n========== SEARCH STUDENT ==========")

    student_id = input("Enter Student ID: ").strip()

    for student in students:

        if student["id"] == student_id:

            display_student(student)
            return

    print("Student not found!")


# ==========================================
# FUNCTION 8: Display All Students
# ==========================================

def display_all_students(students):

    print("\n========== ALL STUDENTS ==========")

    if not students:

        print("No student records available.")
        return

    print(
        f"{'ID':<12}"
        f"{'NAME':<20}"
        f"{'AVERAGE':<12}"
        f"{'GRADE':<10}"
    )

    print("-" * 54)

    for student in students:

        total = sum(student["marks"])

        average = total / len(SUBJECTS)

        grade = calculate_grade(average)

        print(
            f"{student['id']:<12}"
            f"{student['name']:<20}"
            f"{average:<12.2f}"
            f"{grade:<10}"
        )


# ==========================================
# FUNCTION 9: Highest Scoring Student
# ==========================================

def highest_scoring_student(students):

    if not students:

        print("No student records available.")
        return

    highest_student = max(
        students,
        key=lambda student: sum(student["marks"])
    )

    print("\n========== TOPPER ==========")

    display_student(highest_student)


# ==========================================
# FUNCTION 10: Class Average
# ==========================================

def calculate_class_average(students):

    if not students:

        print("No student records available.")
        return

    total_average = sum(
        sum(student["marks"]) / len(SUBJECTS)
        for student in students
    )

    class_average = total_average / len(students)

    print("\n========== CLASS STATISTICS ==========")

    print("Total Students :", len(students))

    print(f"Class Average  : {class_average:.2f}")


# ==========================================
# FUNCTION 11: Main Menu
# ==========================================

def main():

    students = load_students()

    while True:

        print("\n")
        print("========================================")
        print("          STUDENT GRADE MANAGER")
        print("========================================")

        print("1. Add Student")
        print("2. View Student Details")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Highest Scoring Student")
        print("6. Calculate Class Average")
        print("7. Exit")

        print("========================================")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":

            add_student(students)

        elif choice == "2":

            student_id = input(
                "Enter Student ID: "
            ).strip()

            found = False

            for student in students:

                if student["id"] == student_id:

                    display_student(student)
                    found = True
                    break

            if not found:
                print("Student not found!")

        elif choice == "3":

            search_student(students)

        elif choice == "4":

            display_all_students(students)

        elif choice == "5":

            highest_scoring_student(students)

        elif choice == "6":

            calculate_class_average(students)

        elif choice == "7":

            print("\nThank you for using Student Grade Manager!")
            print("Application closed successfully.")

            break

        else:

            print("Invalid choice! Please select 1 to 7.")


# ==========================================
# PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":

    main()
