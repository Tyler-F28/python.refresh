# Processing and Output: count down from 3
countdown = 3
while countdown > 0:
    print(countdown)
    countdown = countdown - 1     # without this line the loop never ends
print("Go!")
# Processing: a counter and a running total start at 0
count = 0
total = 0

# Input: keep reading amounts until the user types 0
amount = int(input("Amount (0 to stop): "))
while amount != 0:
    count = count + 1
    total = total + amount
    amount = int(input("Amount (0 to stop): "))

# Output
print(f"You entered {count} amounts. Total: {total}")
# Input: ask for a team size from 1 to 5
team_size = int(input("Team size (1-5): "))

# Processing: while the answer is out of range, complain and ask again
while team_size < 1 or team_size > 5:
    print("Please enter 1 to 5.")
    team_size = int(input("Team size (1-5): "))

# Output: we only get here with a good answer
print(f"Team of {team_size} saved.")
# Output: print 1 through 5
for number in range(1, 6):
    print(number)
# Input: ask how high to count
last = int(input("Count up to: "))

# Output: last is the N here, so range(1, last + 1) counts 1 to last
for number in range(1, last + 1):
    print(number)
# Output: a small times table using the loop variable
for row in range(1, 4):
    print(f"{row} x 7 = {row * 7}")
# Input: ask how many times to cheer
times = int(input("How many cheers? "))

# Output: repeat the cheer that many times
for count in range(times):
    print("Go team!")                 # count is never used - it is only there because for needs a variable

# Processing: a running total starts at 0
total = 0

# Input: ask how many scores, then ask for that many
how_many = int(input("How many scores? "))
for count in range(how_many):
    score = int(input("Score: "))
    total = total + score

# Output
print(f"Total of {how_many} scores: {total}")
# Processing: build a bar of # characters, one per point
points = 6
bar = ""
for count in range(points):
    bar = bar + "#"

# Output
print("Points: " + bar)
# Processing: find the first number from 1 to 50 that divides evenly by 7 and by 4
for number in range(1, 51):
    if number % 7 == 0 and number % 4 == 0:
        print(f"Found it: {number}")
        break                         # stop looking
print("Search done.")

# Processing: print 1 to 6 but skip 4
for number in range(1, 7):
    if number == 4:
        continue                      # jump back to the top of the loop
    print(number, end=" ")            # end=" " prints a space instead of a new line
print()
import random

# Processing: roll two dice
die1 = random.randint(1, 6)
die2 = random.randint(1, 6)

# Output
print(f"You rolled {die1} and {die2} for a total of {die1 + die2}.")
import random

rounds_played = 0
again = "y"

# Outer loop: one pass = one round
while again == "y" or again == "Y":
    rounds_played = rounds_played + 1

    # Processing: flip a coin 3 times and count heads (inner loop)
    heads = 0
    for flip in range(3):
        if random.randint(0, 1) == 1:
            heads = heads + 1

    # Output
    print(f"Round {rounds_played}: {heads} heads out of 3")

    # Input: ask at the BOTTOM of the outer loop
    again = input("Flip again? (y/n): ")

print(f"Rounds played: {rounds_played}")
