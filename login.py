def login(username, password):

    if username == "admin" and password == "admin123":
        print("Login successful")

    else:
        print("Invalid username or password")


login("admin", "admin123")