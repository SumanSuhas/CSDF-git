message = input("Enter an online message: ").lower()

words = ["follow you", "threat",
         "blackmail", "harass",
         "personal information"]

detected = False

for word in words:
    if word in message:
        print("Warning: Suspicious content:", word)
        detected = True

if not detected:
    print("No listed warning terms detected.")
