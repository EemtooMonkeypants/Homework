number = input("Enter a number: ")

if number[0] == '-':
    number = number[1:]

print("The number of digits is:", len(number))