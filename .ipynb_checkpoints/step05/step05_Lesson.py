# Define the function (nothing prints yet)
def print_welcome():
    print("Welcome to the BPA Snack Bar!")
    print("-" * 29)

# Call it twice
print_welcome()
print_welcome()
def greet(name):                # name is the parameter
    print(f"Hello, {name}! Welcome to class.")

greet("Avery")                  # "Avery" is the argument
greet("Blake")
def add_tax(price):
    total = price * 1.0675      # 6.75% tax
    return total                # send the answer back

cost = add_tax(20.00)           # cost gets the returned value
print(f"Total: ${cost:.2f}")
def double(number):
    return number * 2

print(double(4) + double(10))   # 8 + 20
def area_print(width, height):
    print(width * height)       # shows the answer, but gives nothing back

def area_return(width, height):
    return width * height       # gives the answer back

room = area_return(10, 12)      # room is 120
print(f"Two rooms: {room * 2} square feet")
def calculate_tip(bill, percent):
    """Purpose: work out the tip on a restaurant bill.
    Parameters: bill (float) - the bill amount
                percent (int) - the tip percent, like 20
    Returns: the tip amount (float)
    """
    return bill * percent / 100

print(f"Tip: ${calculate_tip(40.00, 20):.2f}")
def letter_grade(score):
    """Purpose: turn a number score into a letter grade.
    Parameters: score (int) - the score from 0 to 100
    Returns: the letter grade (str)
    """
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

for score in [95, 83, 61]:
    print(f"{score}: {letter_grade(score)}")
def calculate_total(price, quantity):
    """Purpose: work out the cost of an order.
    Parameters: price (float) - price of one item
                quantity (int) - how many items
    Returns: the total cost (float)
    """
    return price * quantity

def main():
    """Purpose: run the program. Parameters: none. Returns: nothing"""
    # Input
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    # Processing
    total = calculate_total(price, quantity)
    # Output
    print(f"Total: ${total:.2f}")

# Start the program
if __name__ == "__main__":
    main()