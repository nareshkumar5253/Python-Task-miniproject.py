# Function to calculate grade
def get_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"


# Function to create report card
def student_report():
    name = input("Enter student name: ")

    marks = {
        "Maths": int(input("Enter Maths marks: ")),
        "Science": int(input("Enter Science marks: ")),
        "English": int(input("Enter English marks: "))
    }

    total = sum(marks.values())
    average = total / 3
    grade = get_grade(average)

# Print Report Card
    print("\n===== REPORT CARD =====")
    print(f"Name    : {name}")
    print("----------------------")

    for subject, mark in marks.items():
        print(f"{subject:<10}: {mark}")

    print("----------------------")
    print(f"Total   : {total}")
    print(f"Average : {average:.2f}")
    print(f"Grade   : {grade}")
    print("======================\n")


# Run program
student_report()