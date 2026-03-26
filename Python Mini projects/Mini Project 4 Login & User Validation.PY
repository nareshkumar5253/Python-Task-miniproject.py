# Store users
users = {
    "naresh": "nar123",
    "naveen": "pass",
    "meena": "abc12"
}

# Login
username = input("Enter username: ")
password = input("Enter password: ")

# Validate
if username in users and users[username] == password:
    print("Login Successful ")
else:
    print("Invalid Username or Password ")