#Name: Tyler Farrell
#Date: 12/14/2026
#Program: Price List - ask for price and print the formatted list

def get_price(count):
    prices = []
    for i in range(count):
        price = float(input(f"Price {i + 1}: "))
        prices.append(price)
    return prices

def print_price(prices):
    print("\nPrice List:")
    for i in range(len(prices)):
        print(f"Price {i + 1}: ${prices[i]:.2f}")











prices = get_price(4)
print_price(prices)