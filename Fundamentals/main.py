# number = int(input("Enter number: "))
# if number % 2 == 0:
#     print("The number is even")
# else:
#     print("The number is odd")


    # Write a Python program that takes a number as input and prints the multiplication table of that number from 1 to 10.
# number = int(input("Enter number: "))
# for i in range(1, 11):
#     print(f'{number}x{i}={number*i}')

# Write a Python program that takes a number as input and prints the sum of all numbers from 1 to that number.
# number = int(input("Enter number: "))
# total = 0
# for i in range(1,number+1):
#     total+=i
# print(total)

# Write a Python program that takes a string as input and counts the number of vowels (a, e, i, o, u) in it.
# line = input("Enter string: ").lower()
# count = 0
# vowels = "aeiou"
# for letter in line:
#     if letter in vowels:
#         count+=1
# print("Vowels: ", count)

# Write a Python program that takes a number as input and checks whether it is a prime number.
# number = int(input("Enter number: "))
# if number <= 1:
#     print("not prime")
# else:
#     number_prime = True
#     for i in range(2, number):
#         if number % i == 0:
#             number_prime = False
#             break
#     if number_prime:
#         print("Number is prime")
#     else:
#         print("not prime")

# Write a Python program that takes a number as input and checks whether it is a palindrome number.
number = int(input("Enter number: "))
original = number
reverse = 0
while number > 0:
    digit = number % 10
    reverse = reverse *10 + digit
    number = number//10

if original == reverse:
    print("palindrome")
else:
    print("not palindrome")