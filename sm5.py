users = [
    {"name":"Arjun","mood":"happy","interest":"music"},
    {"name":"Priya","mood":"sad","interest":"reading"},
    {"name":"Rahul","mood":"happy","interest":"music"},
]

mood = input("Enter mood: ")
interest = input("Enter interest: ")

for u in users:
    if u["mood"] == mood and u["interest"] == interest:
        print("Perfect match:", u["name"])