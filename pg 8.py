
login_records = []

while True:
    username = input("Enter username: ")

    if username == "exit":
        break

    login_records.append(username)
    print("Login recorded successfully")

print("\nCybercafe Login Records")

for user in login_records:
    print("User:", user)
