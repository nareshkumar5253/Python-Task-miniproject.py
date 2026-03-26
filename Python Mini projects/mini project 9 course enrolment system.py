students = []

while True:
    print("1.Add 2.Update 3.Show 4.Exit")
    ch = input("Choice: ")

    # Add Student
    if ch == "1":
        name = input("Enter name: ")
        courses = input("Enter courses (comma separated): ").split(",")

        students.append({"name": name, "courses": courses})
        print("Student added\n")

    # Update Courses
    elif ch == "2":
        name = input("Enter name to update: ")

        for s in students:
            if s["name"] == name:
                s["courses"] = input("Enter new courses: ").split(",")
                print("Updated\n")
                break
        else:
            print("Student not found\n")

    # Show Students
    elif ch == "3":
        for s in students:
            print("Name:", s["name"])
            print("Courses:", ",".join(s["courses"]))
            print()

    elif ch == "4":
        break

    else:
        print("Wrong choice\n")