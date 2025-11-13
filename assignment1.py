#Question 1 Python program to print hello word
from test.test_long import truediv

print("Hello, world!") # print function displays content

# Question 2 program for my name and greeting
name = input("enter your name!") #ask for username
print(f"hello, {name}!") #personalized greeting

#Question 3 Demonstrating variables
your_name = "Homsi" #string
old = 12 # integer
weight = 13.4 # floating point number
#printing and adding \n for new line
print(f"hello {your_name} ! \n you are: {old} years old \n you have {weight} kilos")

# Question 4 expression and statement
school = "Camp kigali" #statement does something.
x = len(school) #expression produce value
print(x)

#Question 5
#REPL Read Evaluate Print Loop
a= 2 #read
b= 3 #read
c= a+b #evaluate
print(c) #printing result
print([d*d for d in range(4)]) #using loop to print squares of numbers from 0 to 3

# Question 6 converting Celsius to fahrenheit
C= int(input("Enter temp in Celsius")) #Entering temp in Celsius in integer datatype
F= ((C*(9/5)) +32) #calculating conversion
print(f"temperature in fahrenheit is {F} ") #printing temp

#Question 7

sentence = input("Enter a sentence: ")  # Ask the user to input a sentence

print("Total number of characters:", len(sentence))  # Print total number of characters in the sentence using len function

print("Uppercase version:", sentence.upper())  # Print the sentence converted to uppercase

if "Python" in sentence:  # Check if the word "Python" is in the sentence
    print("The sentence contains the word 'Python'.")  # Inform the user that "Python" is present
else:
    print("The sentence does NOT contain the word 'Python'.")  # Inform the user that "Python" is not present

#Question number 8
is_raining = True
have_umbrella = True
if is_raining and have_umbrella: #using if condition
   print("you can go outside, with your umbrella") #here you can go if all is true
elif is_raining and not have_umbrella:
    print("you have to stay inside!") #you can not go as one is false
else:
    print("It is not raining you can go outside") # situation where no umbrella and no rain you can go

#Question 9
current_age = 23  # Numeric data type representing your current age
name = "Homsi"  # String data type representing your name

next_year_age = current_age + 1  # Calculate age for next year

print(name + ", next year you will be " + str(next_year_age) + " years old.")  # Combine string and number

#Question 10

num1 =int(input("Enter first number")) #entering first number from keyboard
num2 = int(input("Enter second number")) #entering second number from keyboard
if num1>num2: # checking graeter using > operator
    print(+num1,"is the greatest number is")#displaing first number as greatest
elif num2>num1:# checking graeter using > operator
    print(+num2, "is the greatest number")

else: #remaining condition
    print("numbers are equal")

# Question 11 odd or even
number =int(input("Enter first number")) #entering first number from keyboard
if (number %2):
    print("number is odd")
else:
    print("number is Even")

#Question 12
age = int(input("Enter your age: "))  # Ask the user to input their age and convert it to an integer

if age < 13:  # Check if the age is less than 13
    print("You are a child.")  # Print child category
elif age <= 19:  # Check if the age is between 13 and 19
    print("You are a teenager.")  # Print teenager category
else:  # If age is 20 or more
    print("You are an adult.")  # Print adult category

#Question 13
score = int(input("Enter your score: "))  # Ask the user to input their score and convert it to an integer

if 80 <= score <= 100:  # Check if the score is between 80 and 100
    print("Excellent")  # Print "Excellent" for high scores
elif 60 <= score <= 79:  # Check if the score is between 60 and 79
    print("Good")  # Print "Good" for moderate scores
else:  # If the score is below 60
    print("Needs Improvement")  # Print "Needs Improvement" for low scores

#Question 14
# Stored credentials
stored_username = "admin"  # Predefined username
stored_password = "1234"  # Predefined password

# Ask user for input
username = input("Enter your username: ")  # Prompt for username
password = input("Enter your password: ")  # Prompt for password

# Check credentials
if username == stored_username and password == stored_password:  # Compare input with stored values
    print("Login successful!")  # If both match
else:
    print("Access denied.")  # If either doesn't match

#Question 15

fruits = ["apple", "banana", "mango", "orange", "grape"]  # Initial list of five fruits

fruits.append("pineapple")  # Add a new fruit to the list

fruits.remove("banana")  # Remove one existing fruit from the list

print("Final list of fruits:", fruits)  # Print the updated list

#Question 16

student_info = (1023, "Homsi", "Information Technology")  # Tuple storing ID, name, and course

print("Student ID:", student_info[0])  # Access and print ID
print("Name:", student_info[1])  # Access and print name
print("Course:", student_info[2])  # Access and print course

# Formatted sentence
print(f"{student_info[1]} (ID: {student_info[0]}) is enrolled in {student_info[2]}.")  # Print all in one sentence

#Question 17

# Dictionary of student names and their grades
grades = {
    "Alice": 85,
    "Bob": 42,
    "Charlie": 67,
    "Diana": 90,
    "Ethan": 49
}

# Print names of students who scored above 50
print("Students who scored above 50:")
for name, score in grades.items():  # Loop through each key-value pair
    if score > 50:  # Check if the score is greater than 50
        print(name)  # Print the student's name

# Question 18

# Original dictionary of student grades
grades = {
    "Alice": 85,
    "Bob": 42,
    "Charlie": 67,
    "Diana": 90,
    "Ethan": 49
}

grades["Charlie"] = 75  # Update Charlie's grade

del grades["Bob"]  # Delete Bob's entry from the dictionary

print("Updated student grades:", grades)  # Print the modified dictionary

#Question 19

# Create two sets
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# Union: all unique elements from both sets
print("Union:", set1 | set2)  # Output: {1, 2, 3, 4, 5, 6}

# Intersection: elements common to both sets
print("Intersection:", set1 & set2)  # Output: {3, 4}

# Difference: elements in set1 but not in set2
print("Difference (set1 - set2):", set1 - set2)  # Output: {1, 2}

#Question 20

for number in range(1, 11):  # Loop from 1 to 10
    print(number)  # Print each number on a separate line

#Question 21

number = input("Enter a number (type 0 to stop): ")  # Ask for the first number

while number != "0":  # Continue looping as long as the input is not "0"
    print("You entered:", number)  # Print the entered number
    number = input("Enter another number (type 0 to stop): ")  # Ask again

print("Loop ended. You typed 0.")  # Final message after exiting the loop

#Question 22

even_numbers = [x for x in range(1, 31) if x % 2 == 0]  # Generate even numbers from 1 to 30
print("Even numbers between 1 and 30:", even_numbers)  # Print the list

#Question 23
# Dictionary with names as keys and ages as values
people = {
    "John": 25,
    "Mary": 30,
    "Ali": 22
}
# Loop through the dictionary and print formatted sentences
for name, age in people.items():  # Access each name and age
    print(f"{name} is {age} years old.")  # Print sentence using f-string

#Question 24

for i in range(1, 6):  # Outer loop for rows (1 to 5)
    for j in range(1, 6):  # Inner loop for columns (1 to 5)
        print(f"{i} x {j} = {i * j}")  # Print the multiplication result
    print()  # Print a blank line after each row for readability
