#Check whether a number is even or odd.
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

#Check positive, negative or zero.
num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")


#Find the largest of three numbers.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


#Perform basic arithmetic operations.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Cannot divide by zero")



#multiplication_table
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


#factorial
num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial:", fact)


#fibonacci_series
num = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(num):
    print(a, end=" ")
    a, b = b, a + b



#prime_number
num = int(input("Enter a number: "))

if num <= 1:
    print("Not a Prime Number")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")



#reverse_string
text = input("Enter a string: ")

reverse = text[::-1]

print("Reverse String:", reverse)



#palindrome
text = input("Enter a word: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")



#largest_list_element
numbers = [10, 25, 5, 60, 15]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest Number:", largest)



#remove_duplicates
numbers = [10, 20, 10, 30, 20, 40]

new_list = []

for num in numbers:
    if num not in new_list:
        new_list.append(num)

print("Original List:", numbers)
print("Updated List:", new_list)


#function_example
def addition(a, b):
    result = a + b
    return result


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

answer = addition(num1, num2)

print("Addition:", answer)


#class_and_object
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)


s1 = Student("Gajanan", 23)

s1.display()


#inheritance
class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


d1 = Dog()

d1.eat()
d1.bark()


#Anagram Checker

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if sorted(str1.lower()) == sorted(str2.lower()):
    print("Strings are Anagrams")
else:
    print("Strings are not Anagrams")


# remove duplicate elements from list

numbers = [10, 20, 10, 30, 40, 20, 50]

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("Original List:", numbers)
print("Without Duplicates:", unique_numbers)


#Password Strength Checker

password = input("Enter your password: ")

if len(password) < 8:
    print("Weak Password")

elif password.isalnum() and password.isalpha():
    print("Medium Password")

elif any(char.isdigit() for char in password) and any(char.isalpha() for char in password):
    print("Good Password")

else:
    print("Strong Password")


#Find Missing Number in a List

numbers = [1, 2, 3, 5, 6, 7, 8]

n = 8

total = n * (n + 1) // 2
actual_sum = sum(numbers)

missing = total - actual_sum

print("Missing number:", missing)



#Convert Decimal to Binary Without Using bin()

num = int(input("Enter a decimal number: "))

binary = ""

if num == 0:
    binary = "0"

while num > 0:
    remainder = num % 2
    binary = str(remainder) + binary
    num = num // 2

print("Binary number:", binary)
