food = ["pizza", "tacos", 'ramen', 'wings']
for i in range(len(food)):
    print(f"{i+1}. {food[i]}")

state = ['Ohio', 'Texas', 'Maine', 'Utah', 'Iowa']
print(f'The first state in the list is {state[0]}')
print(f'The last state in the list is {state[-1]}')
print(f'count of states in the list is {len(state)}')

ingredients = ['milk', 'bread', 'eggs']
print(ingredients)
ingredients.append('Juice')
ingredients[1]= 'Bagels'
print(ingredients)

menu = ['Chips', 'Pretzels', 'Popcorn', 'Trail mix']
print('--- Snack Menu ---')
for i in range(len(menu)):
    print(f"{i+1}. {menu[i]}")


name1 = input("Enter a name: ")
name2 = input("Enter another name: ")
name3 = input("Enter a third name: ")

print(f' Player name: {name1}')
print(f' Player name: {name2}')
print(f' Player name: {name3}')
print(f'Team: {name1}, {name2}, {name3}')

prices = [4.99, 12.50, 3.25, 8.00]
total = 0
for price in prices:
    total = total + price
print(f'Total: ${total:.2f}')
average = total / len(prices)
print(f'Average: ${average:.2f}')
scores = [88, 64, 92, 71, 55, 79, 100]
passing = 0
for score in scores:
    if score >= 70:
        passing = passing + 1
print(f'{passing} of {len(scores)} scores are passing.')
temp = [61, 58, 67, 72, 64, 59, 70]
highest = temp[0]
for t in temp:
    if t > highest:
        highest = t
print(f'Highest: {highest}')
lowest = temp[0]
day = temp[0]
for t in temp:
    if t < lowest:
        day = t
        lowest = t
print(f'Lowest: {lowest} on day {temp.index(day) + 1}')
list = []
while True:
    item = input('Item (done to stop): ')
    if item == 'done':
        break
    list.append(item)
print(f'You packed {len(list)} items:')
for i in range(len(list)):
    print(f"- {list[i]} \n")

times = [48, 52, 45, 50, 47]
print(sorted(f'{times}'))
print(sorted(f'{times}', reverse=True))
print(f'original: {times}')
quiz_scores = [88, 64, 92, 71, 55, 79, 100]
test_scores = [90, 80, 84, 98, 78]

def average(scores):
    total = 0
    for score in scores:
        total = total + score
    return total / len(scores)

print(f'quiz average: {average(quiz_scores):.2f}')
print(f'test average: {average(test_scores):.2f}')