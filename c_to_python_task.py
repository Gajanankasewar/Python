#even odd
num=int(input("Enter Any Number: "))
if(num%2==0):
    print("Even Number")
else:
    print("Odd number")


#swap two numbers using third variable
num1=int(input("Enter First Numbers: "))
num2=int(input("Enter Second Numbers "))

print("Before swapping: ",num1)
print("After swapping: ",num2)

temp=num1
num1=num2
num2=temp

print("After swapping num1: ",num1)
print("After Swapping Num2", num2)


#Swap two numbers without using third variable
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))

a=a+b
b=a-b
a=a-b
print(a)
print(b)



#count the digits of this numbers 768547
num=768547
count=len(str(num))
print(count)


#count the digit without built-in function
num=768547
count=0
while num>0:
    num=num//10
    count+=1
print("The total Count: ",count)


#print the sum of digits of numbers 5874979
number=5874979
sum=0
while number>0:
    digit=number%10
    sum=sum+digit
    number=number//10
print(sum)


#Check the largest Numbe among three numbers
n1=int(input("Eneter 1st number: "))
n2=int(input("Enter 2nd Number: "))
n3=int(input("Enter 3rd Number: "))

if n1>n2 and n1>n3:
    print("Greater Number is: ",n1)

elif n2>n1 and n2>n3:
    print("greater number is: ",n2)

else:
    print("greater number is: ",n3)


#Print 1 to 10 Fibonacci Series
a = 0
b = 1
count = 1

while count <= 10:
    print(a)
    c = a + b
    a = b
    b = c
    count = count + 1


number = 1

while number <= 100:
    print(number)
    number = number + 2



#check wheather the given character in uppercase or lowercase
ch=str(input("Enter any string: "))
if ch.islower():
    print("Given character is in Lowercase")
elif ch.isupper():
    print("Given character is in Uppercase")
else:
    print("invalid input")


#check whether a given character is an alphabet, digit, or special symbol
ch=input("Enter any character: ")
if ch.isalpha():
    print("alphabet")

elif ch.isdigit():
    print("digit")

else:
    print("Special Symbol")


#lower to upper and upper to lower
ch=input("Enter any string: ")

if ch.islower():
    print(ch.upper())

elif ch.upper():
    print(ch.lower())

else:
    print("wrong input")


#check season Monsoon,Summer,Winter using Match Case
season=int(input("Enter Any Number: "))

match season:
    case 1:
        print("Summer")

    case 2:
        print("Winter")

    case 3:
        print("Rainy season")

    case 4:
        print("invalid input")


#Fibonaccii Series using for loop
a=0
b=1
for i in range(10):
    c=a+b
    a=b
    b=c


#Solid Square Pattern (4 × 4)
for i in range(4):
    for j in range(4):
        print("*", end=" ")
    print()


#Right angle triangle
for i in range(1, 5):
    for j in range(i):
        print("*", end=" ")
    print()


#Inverted Right-Angled Triangle
for i in range(4, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


#Number Triangle
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


#Repeat Number pattern
for i in range(1, 5):
    for j in range(i):
        print(i, end=" ")
    print()


