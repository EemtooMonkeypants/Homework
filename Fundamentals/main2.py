# numbers = [10, 45, 32, 67, 67, 23]
# largest = max(numbers)
# second_largest = 0
# for num in numbers:
#     if num> largest:
#         largest = num
#     elif num > second_largest and num != largest:
#         second_largest = num
# print(second_largest)
# # numbers.sort()
# # numbers.remove(67)
# # numbers.remove(largest)
# # second_largest = max(numbers)
# # print(second_largest)

# numbers = [10, 45, 32, 67, 23]
# for num in numbers:
#     if num < smallest:
#         smallest = num
# print(smallest)

# # Move All Zeros to End (Without Using Sort)
# numbers = [0, 1, 0, 3, 12]
# number2 = []
# for num in numbers:
#     if num != 0:
#         number2.append(num)
# for num in numbers:
#     if num == 0:
#         number2.append(num)
# print(number2)

numbers = [4, 5, 1, 2, 0, 4]

for num in numbers:
    count = 0
    for x in numbers:
        if x == num:
            count += 1
    if count == 1:
        print(num)
        break