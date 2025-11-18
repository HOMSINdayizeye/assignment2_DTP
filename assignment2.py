# ============================================================
# 1. Input types + convert all to strings in a list
# ============================================================

s = input("Enter a string: ")
i = int(input("Enter an integer: "))
f = float(input("Enter a float: "))

print(type(s), type(i), type(f))  # print types

result = [str(s), str(i), str(f)]  # convert to strings
print(result)


# ============================================================
# 2. Fix bug and explanation
# ============================================================

x = "25"
y = 5
print(int(x) * y)  # convert string to int before multiplying


# ============================================================
# 3. Celsius to Kelvin and Fahrenheit
# ============================================================

c = float(input("Celsius: "))
k = c + 273.15
f = (c * 9/5) + 32

print(k, type(k))
print(f, type(f))


# ============================================================
# 4. Swap variables using multiple assignment
# ============================================================

a, b = 5, 10
a, b = b, a  # swap
print(a, b)


# ============================================================
# 5. Create variables in one line and update them
# ============================================================

a, b, c = 1, 2, 3
a, b, c = 10, 20, 30
print(a, b, c)


# ============================================================
# 6. Unpack list into variables
# ============================================================

data = ["Python", 3.12, True, 500]
lang, version, status, value = data
print(lang, version, status, value)


# ============================================================
# 7. Convert age input to int with validation
# ============================================================

age = input("Enter age: ")

if age.isdigit():
    age = int(age)
    print("Valid age:", age)
else:
    print("Invalid input. Please enter numbers only.")


# ============================================================
# 8. Convert list of strings to integers
# ============================================================

nums = ["1", "2", "10", "25"]
nums = [int(x) for x in nums]
print(nums)


# ============================================================
# 9. Convert all mixed items to strings
# ============================================================

items = [True, 55, 3.14, "hello"]
items = [str(x) for x in items]
print(items)


# ============================================================
# 10. Ask user for 5 values and print first, last, full list
# ============================================================

values = []
for _ in range(5):
    values.append(input("Enter value: "))

print("First:", values[0])
print("Last:", values[-1])
print("All:", values)


# ============================================================
# 11. List 1–50 and print even numbers
# ============================================================

nums = list(range(1, 51))
evens = [n for n in nums if n % 2 == 0]
print(evens)


# ============================================================
# 12. Generate 10 random integers (1–100)
# ============================================================

import random
rand_nums = [random.randint(1, 100) for _ in range(10)]
print(rand_nums)


# ============================================================
# 13. Modify fruits list
# ============================================================

fruits = ["apple", "banana", "mango"]
fruits.append("orange")
fruits.insert(1, "kiwi")
fruits[fruits.index("banana")] = "grapes"
fruits.remove("mango")
print(fruits)


# ============================================================
# 14. Remove duplicates without using set()
# ============================================================

lst = [1, 2, 2, 3, 4, 4, 5]
unique = []
for x in lst:
    if x not in unique:
        unique.append(x)
print(unique)


# ============================================================
# 15. Convert list of names to uppercase
# ============================================================

names = ["john", "mary", "alice"]
names_upper = [n.upper() for n in names]
print(names_upper)


# ============================================================
# 16. Sort alphabetically (case-insensitive) then reverse
# ============================================================

words = ["python", "Java", "ruby", "C++", "Go"]
words.sort(key=str.lower)
words.reverse()
print(words)


# ============================================================
# 17. Sort list of dictionaries by age
# ============================================================

users = [
    {"name": "A", "age": 30},
    {"name": "B", "age": 22},
    {"name": "C", "age": 27},
]

users_sorted = sorted(users, key=lambda u: u["age"])
print(users_sorted)


# ============================================================
# 18. Sort list in descending order without reverse()
# ============================================================

nums = [10, 4, 2, 50, 3]
nums = sorted(nums, key=lambda x: -x)
print(nums)


# ============================================================
# 19. Slicing on range list 1–20
# ============================================================

nums = list(range(1, 21))

first5 = nums[:5]
last5 = nums[-5:]
even_positions = nums[1::2]
reversed_list = nums[::-1]

print(first5)
print(last5)
print(even_positions)
print(reversed_list)


# ============================================================
# 20. Slice list to get middle items only
# ============================================================

data = [100, 200, 300, 400, 500]
middle = data[1:-1]
print(middle)


# ============================================================
# 21. Join list letters into a word
# ============================================================

letters = ["P", "y", "t", "h", "o", "n"]
word = "".join(letters)
print(word)


# ============================================================
# 22. Multiples of 3, multiples of 5, multiples of both (1–30)
# ============================================================

nums = list(range(1, 31))

m3 = [x for x in nums if x % 3 == 0]
m5 = [x for x in nums if x % 5 == 0]
both = [x for x in nums if x % 3 == 0 and x % 5 == 0]

print(m3)
print(m5)
print(both)


# ============================================================
# 23. Sentence → split → slice
# ============================================================

sentence = input("Enter a sentence: ")
words = sentence.split()

print(words[:3])     # first 3
print(words[-2:])    # last 2
print(words[::-1])   # reversed


# ============================================================
# 24. Convert CSV-style string into list of lists
# ============================================================

s = "John,25,Engineer;Mary,30,Doctor;Sam,22,Designer"
rows = [row.split(",") for row in s.split(";")]
print(rows)


# ============================================================
# 25. Create empty list → add 1–20 → remove odds → sort desc → top 3
# ============================================================

lst = []
for i in range(1, 21):
    lst.append(i)

lst = [x for x in lst if x % 2 == 0]  # remove odd numbers
lst.sort(reverse=True)                # sort descending

top3 = lst[:3]
print(top3)
