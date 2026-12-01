#Tyler Farrell 12/1/26 Software engineering 2

Height = int(input("Enter height (in inches): "))
print(f'Height in inches: {Height}')
age = int(input("Enter age: "))
print(f'Age: {age}')

if Height >= 48 and age >= 10:
    print("You can ride!")
else:
    print("Sorry, you cannot ride.")
