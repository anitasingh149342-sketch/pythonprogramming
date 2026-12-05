# class Student:
#     name="ritika"
#     def study(self):
#         print("studying python at hitech mentor!!!")

# s1=Student()
# print(s1.name)  
# s1.study()  

# constructor==>  __init__() 
# syntax 
# class ClassName:
#     def __init__(self,parameters):
#         self.attrubutes=parameters

# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def   display(self):
#         print(self.name )
#         print(self.age)

# s1=Student("rahul",15)       
# s2=Student("ritika",14) 
# s1.display()      
# s2.display()      


class Mobile:
    brand="apple"
    def call(self):
        print("calling.....")
    def camera(self):
        print("taking photo.....!") 

# m1=Mobile()
# print(m1.brand)
# m1.call()
# m1.camera()

class faculty:
    def putdata(self):
        self.id=int(input("enter faculty id "))
        self.name=input("enter name ")
        self.salary= float(input("enter salary " ))
    def display(self):
        print("faculty id =",self.id)    
        print("faculty name =",self.name)    
        print("faculty salary =",self.salary)    

# a=faculty()
# a.putdata()
# a.display()  
# b.faculty()   

# 3.Encapsulation
# 4.Inheritance
# 5.Polymorphism
# 6.Abstraction


# 3.Encapsulation

# class Laptop:
#     brand="lenovo"
#     price=15000
#     def show_details(self):
#          print("brand:",self.brand)  
#          print("Price:",self.price)  
# m1 = Laptop()
# m1.show_details()

# Syntax of encapsulation 

# Public       name    accessible from anywhere
# protected    _name   sublcass use/intended for internal
# private     __name   

# public varable 
# class Girl:
#     def __init__(self):
#         self.name="Ritika"
# g1=Girl()
# print(g1.name)
# private varable 
class Girl:
    def __init__(self):
        self.__name="Ritika"  #private variable

    def show_name(self):
        print(" name:",self.__name)     
# g1=Girl()
# g1.show_name()
# print(g1.__name) give erorr due to name-mangled

# Getter==> used to read private data
# setter==> used to update private data

class StuDent:
    def __init__(self,marks):
        self.__marks=marks
   #getter
    def get_marks(self):
     return self.__marks
     #setter method
    def set_marks(self,marks):
     if marks>=0 and marks<=100:
        self.__marks=marks
     else:
        print("invalid marks!!")     

std=StuDent(30)
print(std.get_marks())
std.set_marks(123)
print(std.get_marks())
std.set_marks(12)
print(std.get_marks())


# 4.Inheritance==> A class can use properties and methods of a parent class.
# Single inheritance
# class Parent:
#     #parent class properties
#     pass

# class child(Parent):
#     #child class properties
#     pass

class Father:
    def house(self):
        print("father house..")

class Son(Father):
    def bike(self):
        print("son has bike!")       

s1=Son()
s1.house()
s1.bike()
class Animal():
      def eat(self):
        print("Animal is eating")
      def sleep(self):
        print("Animal is sleeping!")  
class Dog(Animal):
    def bark(self):
        print("Dog is barking!")
d1=Dog()  
d1.eat()
d1.sleep()
d1.bark()  

class Parent:
    name="rahul"
    age=40
class Child(Parent):
    def show(self):
        print("NAme:",self.name)    
        print("Age:",self.age) 
        
C1=Child()           
C1.show()

# 2. multiple inheritance
# one child inehrit two parents
class Father():
    def father_property(self):
        print("father has a car...")
class Mother():
    def mother_property(self):
        print("mother has gold...")

class Child(Father,Mother):
    def Child_property(self):
        print("child has bike!...")   

C1=Child()      
C1.father_property()
C1.mother_property()
C1.Child_property()  

# 3.multilevel inheritance
class GrandFather():
    def land(self):
        print("Grandfather has a land...")
class Father(GrandFather):
    def house(self):
        print("father has his own house !!...")

class Child(Father):
    def bike(self):
        print("child has bike!...")   

s1=Child()        
s1.land()
s1.house()
s1.bike()
# one class inherit another classand a third class inherots second class
# 4.Hierarchical Inheritance
# muliple child inherit one parent 
class Animal():
      def eat(self):
        print("Animal is eating")
      def sleep(self):
        print("Animal is sleeping!")  
class Dog(Animal):
    def bark(self):
        print("Dog is barking!")
class Cat(Animal):
    def meow(self):
        print("cat is meowing....")

d1=Dog()
c1=Cat()                
d1.eat()
d1.bark()
c1.eat()
c1.meow()
# 5. Hybrid inheritance==>when tow or more types of inheritence are combined in a single program.
