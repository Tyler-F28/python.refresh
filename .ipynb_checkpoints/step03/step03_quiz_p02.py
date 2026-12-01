#Tyler Farrell 12/1/26 Software engineering 2

CHILDPRICE = 5.65
ADULTPRICE = 10.00
SENIORPRICE = 6.00

age = int(input("Enter age: "))
print(f'Age: {age}')
if age <= 12:
    print(f'Ticket price: ${CHILDPRICE:.2f}')
elif age >= 13 and age <= 64:
    print(f'Ticket price: ${ADULTPRICE:.2f}')
else:
    print(f'Ticket price: ${SENIORPRICE:.2f}')