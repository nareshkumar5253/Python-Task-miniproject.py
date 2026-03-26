employees = []

# Add Employee
def add():
    name = input("Name: ")
    age = input("Age: ")
    role = input("Role: ")
    salary = input("Salary: ")

    employees.append({"name": name, "age": age, "role": role, "salary": salary})
    print("Added!\n")


# Display Employees
def show():
    for emp in employees:
        print(emp)
    print()


# Update Employee
def update():
    show()
    i = int(input("Enter index: "))
    employees[i]["name"] = input("New name: ")
    print("Updated!\n")


# Delete Employee
def delete():
    show()
    i = int(input("Enter index: "))
    employees.pop(i)
    print("Deleted!\n")


# Menu
while True:
    print("1.Add  2.Show  3.Update  4.Delete  5.Exit")
    ch = input("Choice: ")

    if ch == "1":
        add()
    elif ch == "2":
        show()
    elif ch == "3":
        update()
    elif ch == "4":
        delete()
    elif ch == "5":
        break
    else:
        print("Wrong choice\n")