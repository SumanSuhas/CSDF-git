
vectors = {
    1: "Phishing Email",
    2: "Malicious Website",
    3: "USB Device",
    4: "Weak Password",
    5: "Unpatched Software"
}

print("Common Cyberattack Vectors")

for number, vector in vectors.items():
    print(number, vector)

choice = int(input("Select an attack vector: "))

if choice in vectors:
    print("Selected Attack Vector:", vectors[choice])
else:
    print("Invalid choice")
