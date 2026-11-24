PASSWORD = "python123"
answer = input('Enter the password:')
while answer != PASSWORD:
    print('try again')
    answer = input('Enter the password:')
print('Access granted!')
