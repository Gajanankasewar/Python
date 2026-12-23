class Student:
    Name="Gaju"
    domain="python"

    def result(self):
        print("The Result is Pass")

s1=Student()
s1.result()
print(s1.Name)
print(s1.domain)

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def about(self):
        print("The student Details is: ",self.name,self.age)

s1=Student("pravin",22)
s2=Student("arjun",24)

s1.about()p
s2.about()


class Student:
    def __init__(self,name):
        self.name=name

    def display(self):
        print("Hello",self.name)

s1=Student("pravin")
s2=Student("arjun")
s3=Student("gaurav")
s4=Student("Shiv")

s1.display()
s2.display()
s3.display()
s4.display()

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

s1=Student("janni",24)
print(s1.name)
print(s1.age)

#inheritance
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("dog is barking")

d1=Dog()
d1.bark()
d1.eat()


class Vehicle:
    def start(self):
        print("Vehicle is Starting")

class Bike(Vehicle):
    def ride(self):
        print("Bike is riding")

b=Bike()
b.start()
b.ride()



#multiple Inheritance
class Camera:
    def take_photo(self):
        print("Taking Photo")

class MusicPlayer:
    def play_music(self):
        print("Playing Music")

class SmartPhone(Camera,MusicPlayer):
    def camera(self):
        print("click photo")

s=SmartPhone()
s.take_photo()
s.play_music()
s.camera()


class Printer:
    def print_document(self):
        print("Printing Document")

class Scannerd:
    def scan_document(self):
        print("Scanning document")

class OfficeMachine(Printer,Scannerd):
    pass
o=OfficeMachine()
o.print_document()
o.scan_document()
    

#Multilevel Inheritance
class grandfather:
    def house(self):
        print("Grandfather has House")

class father(grandfather):
    def car(self):
        print("father has Car")

class son(father):
    def bike(self):
        print("Son has bike")

s=son()
s.bike()
s.house()
s.car()
