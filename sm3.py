users = [
    {"name":"Arjun","age":22},
    {"name":"Priya","age":24},
    {"name":"Rahul","age":21},
    {"name":"Anita","age":30}
]

my_age = int(input("Enter your age: "))

for user in users:
    if abs(user["age"] - my_age) <= 3:
        print("Compatible:", user["name"])