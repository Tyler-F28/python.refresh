def print_banner():
    print("====================")
    print("  BPA Python Club")
    print("====================")

print(print_banner())

print(print_banner())

def greet(name):
    print(f"Hello, {name}! Welcome to class.")

name = input("What is your name? ")
greet(name)
def square(number):
    return number * number

for num in range(1, 6):
    print(f"{num} squared is {square(num)}")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))
def average_of_three(num1, num2, num3):
    return (num1 + num2 + num3) / 3

print(f" score 1: {num1}\n score 2: {num2}\n score 3: {num3}")
print(f"Average: {average_of_three(num1, num2, num3)}")
num = int(input("Enter a number: "))
def is_even(number):
    return number % 2 == 0
if is_even(num):
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")
score = float(input("Enter a score (0-100): "))    
def letter_grade(score):
    if score >= 100 or score < 0:
        return "Invalid score"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"
print(f"Score: {score}\nGrade: {letter_grade(score)}")
def calculate_tip(bill, percent):
    return bill * percent / 100

bill = float(input("Enter the bill amount: "))
percent = int(input("Enter the tip percentage: "))
tip = calculate_tip(bill, percent)
print(f"Tip: ${tip:.2f}")    
print(f"Total bill: ${bill + tip:.2f}")
def print_line(symbol, length):
    print(symbol * length)

print_line("*", 10)
print_line("-", 15)
print_line("#", 5)
def calculate_area(width, height):
    return width * height
def calculate_perimeter(width, height):
    return 2 * (width + height)
width = float(input("Enter the width: "))
height = float(input("Enter the height: "))
print(f"Area: {calculate_area(width, height)}")
print(f"Perimeter: {calculate_perimeter(width, height)}")
def to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
for celsius in range(0, 101, 20):
    fahrenheit = to_fahrenheit(celsius)
    print(f"{celsius}°C is {fahrenheit}°F")
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
def bigger(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

print(f'first number: {num1}\nsecond number: {num2}')
print(f'the bigger number: {bigger(num1, num2)}')
def calculate_total(price, quantity):
    return price * quantity
def main():
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    total = calculate_total(price, quantity)
    print(f"Total: ${total:.2f}")

if __name__ == "__main__":
    main()

name = input("Name for the order: ")
PIZZA_PRICE = 11.99
TAX_RATE = 0.0675
def get_pizza_count():
    count = int(input("How many pizzas? (1-10): "))
    while count < 1 or count > 10:
        print("Please enter 1 to 10.")
        count = int(input("How many pizzas? (1-10): "))
    else:
        return count

def calculate_subtotal(pizzas):
    return pizzas * PIZZA_PRICE

def calculate_tax(subtotal):
    return subtotal * TAX_RATE

def print_receipt(pizzas, subtotal, tax, total):
    print(f"\n--- Order for {name} ---")
    print(f"Pizzas: {pizzas}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Total: ${total:.2f}")
def main():
    pizzas = get_pizza_count()
    subtotal = calculate_subtotal(pizzas)
    tax = calculate_tax(subtotal)
    total = subtotal + tax
    print_receipt(pizzas, subtotal, tax, total)
if __name__ == "__main__":
    main()