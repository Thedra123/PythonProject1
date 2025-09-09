# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#
#     def speak(self):
#         print("Some sound")
#
#
# class Dog(Animal):
#     def speak(self):
#         print("Woof")
#
# class Cat (Animal):
#     def speak(self):
#         print("Meow")
#
#
# a= Animal("Unknown Animal")
# d= Dog("Rotweller")
# c=Cat("Chincilla")
#
# def animal_render(animal:Animal):
#     animal.speak()
#
# animal_render(a)
# animal_render(d)
# animal_render(c)
#
# animals=[a,d,c]
# for a in animals:
#     a.speak()
import math
from tkinter.font import names


# class Employee:
#     def __init__(self, name, salary):
#         self.name= name
#         self.salary= salary
#
#
#     def __str__(self):
#         return  f"Name: {self.name}, Salary: {self.salary}"
#
# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)
#         self.department = department
#
#
#     def __str__(self):
#         return f"{super().__str__()}, Department: {self.department}"
#
#
#
#
# e1=Employee("John", 20000)
# m1=Manager("Leyla", 20000, e1)
#
# print(e1)
# print(m1)


# class A:
#     def greet(self):
#         print("Hello from A")
#
# class B:
#     def greet(self):
#         print("Hello from B")
#
#
# class C(A,B):
#     pass
# class D(B,A):
#     pass
#
#
# c=C()
# c.greet()
#
# d=D()
# d.greet()


# class A:
#     def who(self): return 'A'
#
# class B(A):
#     def who(self): return 'B>'+ super().who()
#
# class C(A):
#     def who(self): return "C>"+super().who()
#
#
# class D(B,C):
#     pass
#
#
# d=D()
# print(d.who())

# class Engine:
#     def start(self):
#         print("Engine is starting...")
#
# class Car:
#     def __init__(self, model):
#         self.model = model
#         self.engine = Engine()
#
#     def drive(self):
#         self.engine.start()
#         print(f'{self.model} is driving.')
#
# car=Car("BMW")
# car.drive()


from abc import ABC, abstractmethod


# class PaymentMethod(ABC):
#
#     def __init__(self, payment):
#         self.payment=payment
#
#     @abstractmethod
#     def pay(self, amount:float):
#         pass
#
#
# class CreditCard(PaymentMethod):
#     def __init__(self, payment):
#         super().__init__(payment)
#
#
#     def pay(self, amount:float):
#         print(f"Playing {amount} via PayPal")
#
#
# class PayPal(PaymentMethod):
#     def __init__(self, payment):
#         super().__init__(payment)
#
#     def pay(self, amount:float):
#         print(f"Playing {amount} via PayPal")
#
# creditCart= CreditCard(100)
# creditCart.pay(100)
#
# paypal=PayPal(100)
# paypal.pay(100)


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius= radius

    def area(self):
        return  math.pi * self.radius * self.radius


class Square(Shape):

    def __init__(self, side):
        self.side= side

    def area(self):
        return self.side * self.side

shape=[Circle(15), Square(15)]
for s in shape:
    print(s.area())


