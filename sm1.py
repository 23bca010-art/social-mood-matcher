users = [
    {"name": "Arjun", "mood": "happy"},
    {"name": "Priya", "mood": "sad"},
    {"name": "Rahul", "mood": "happy"},
    {"name": "Anita", "mood": "excited"}
]

user_mood = input("Enter your mood: ")

matches = [u["name"] for u in users if u["mood"] == user_mood]

print("Matching users:", matches)