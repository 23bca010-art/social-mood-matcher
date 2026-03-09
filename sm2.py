users = [
    {"name": "Arjun", "interest": "music"},
    {"name": "Priya", "interest": "sports"},
    {"name": "Rahul", "interest": "music"},
    {"name": "Anita", "interest": "reading"}
]

interest = input("Enter your interest: ")

matches = []

for user in users:
    if user["interest"] == interest:
        matches.append(user["name"])

print("People with same interest:", matches)