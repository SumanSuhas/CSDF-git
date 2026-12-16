print("Information Security - CIA Triad")

print("1. Confidentiality")
print("2. Integrity")
print("3. Availability")

choice = int(input("Select a security principle: "))

if choice == 1:
    print("Confidentiality: Prevent unauthorized data access")
elif choice == 2:
    print("Integrity: Prevent unauthorized data modification")
elif choice == 3:
    print("Availability: Ensure data is accessible when needed")
else:
    print("Invalid choice")
