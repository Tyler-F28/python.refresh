#Tyler Farrell 12/1/26 Software engineering 2

hours = int(input("How many hours did you work this week? "))
print(f'Hours worked: {hours}')
if hours > 40:
    print("overtime")
else:
    print("no overtime")