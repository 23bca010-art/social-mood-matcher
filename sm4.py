users = [
    {"name":"Arjun","city":"Chennai"},
    {"name":"Priya","city":"Delhi"},
    {"name":"Rahul","city":"Chennai"}
]

city = input("Enter your city: ")

matches = [u["name"] for u in users if u["city"] == city]

print("Nearby users:", matches)