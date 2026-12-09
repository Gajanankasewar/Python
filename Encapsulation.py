#public class
class Student:
    def __init__(self):
        self.name="Rahul"

s1=Student()
print(s1.name)


##Protecte memebers
class Student():
    def __init__(self):
        self._marks=85

    def display(self):
        print(self._marks)
      

s2=Student()

s2.display()
print(s2._marks)



##private member
class Student():
    def __init__(self):
        self.__marks=90

    def display(self):
        print(self.__marks)


s1=Student()
s1.display()

