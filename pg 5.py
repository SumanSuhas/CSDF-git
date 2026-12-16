
criminals = {
    1: "Black Hat Hacker",
    2: "Script Kiddie",
    3: "Insider Threat",
    4: "Organized Cybercriminal",
    5: "Hacktivist"
}

print("Types of Cybercriminals")

for key, value in criminals.items():
    print(key, ".", value)

choice = int(input("Enter your choice: "))

if choice in criminals:
    print("Selected:", criminals[choice])
else:
    print("Invalid choice")
