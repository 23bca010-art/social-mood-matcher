user1 = {"music":1, "sports":1, "movies":0}
user2 = {"music":1, "sports":0, "movies":1}

score = 0

for key in user1:
    if user1[key] == user2[key]:
        score += 1

print("Match score:", score)