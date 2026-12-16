email = input("Enter an email message: ").lower()

keywords = ["urgent", "verify account",
            "click here", "password",
            "bank details", "win prize"]

found = False

for word in keywords:
    if word in email:
        found = True
        print("Suspicious keyword detected:", word)

if found:
    print("Warning: This email may be phishing.")
else:
    print("No suspicious keyword detected.")
