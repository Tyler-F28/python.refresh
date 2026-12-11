snacks = {"glorben ooze", "CornHole prosseced", "fried twinks", 'vampire roast', 'processed max'}
scores = {69, 420, 666, 1337, 9001}

print(list(snacks)[4])
print(list(scores)[4])

names =[]
names.append("Farticus Maximus")
names.append("gluteous Maximus")
names.append("Gorlock the Destroyer")
names.append("cancerous Roberto")
names.append("Fornicator the Great")

print(names[4])

prices = []
prices.append(69.99)
prices.append(420.69)
prices.append(666.66)   
prices.append(1337.00)
prices.append(9001.00)

for price in prices:
    print(f"${price:.2f}")

for i in range(len(snacks)):
    print(f"{i+1}. {list(snacks)[i]}")

how_many = int(input("How many scores do you want to enter? "))
for count in range(how_many):
    score = int(input(f"Enter score {count + 1}: "))
    scores.add(score)
scores = [90, 80, 84, 98, 78]
total = 0
passing= 0
for score in scores:
    total= total + score
    if score >= 70:
        passing = passing + 1
average = total / len(scores)
print(f"Total: {total}")
print(f"Passing: {passing}")
print(f"Average: {average}")
highest = scores[0]
for score in scores:
    if score > highest:
        highest = score
print(f"Highest: {highest}")

print(sorted(scores))
print(sorted(scores, reverse=True))