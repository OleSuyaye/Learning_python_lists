#Sum of list
numbers = [3,56,2,7,88,3,2,7,98,90,66,4,2]
total = 0
for i in numbers:
    total += i
print(f"The sum of the numbers list is {total}")

#Maximum number
max_number = numbers[0]
for i in numbers:
    if i > max_number:
        max_number = i
print(f" The maximum number from the list is {max_number}")

#Minimum number
min_number = numbers[0]
for i in numbers:
    if i < min_number:
        min_number = i
print(f" The minimum number from the list is {min_number}")

#Checking if first and last characters are similar
words = ['abc', 'xyz', 'aba', '1221']
count = 0
for i in words:
    if len(i) >1 and i[0] == i[-1]:
        count += 1
print(f"The total number of words with same first and last characters from the list is {count}")