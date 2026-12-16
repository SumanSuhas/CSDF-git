print("CYBERCRIME CLASSIFICATION")
print("1. Phishing")
print("2. Identity Theft")
print("3. Cyberstalking")
print("4. Hacking")
print("5. Online Fraud")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Category: Social Engineering")
elif choice == 2:
    print("Category: Identity-related Crime")
elif choice == 3:
    print("Category: Cyber Harassment")
elif choice == 4:
    print("Category: Unauthorized Access")
elif choice == 5:
    print("Category: Financial Cybercrime")
else:
    print("Invalid Choice")
