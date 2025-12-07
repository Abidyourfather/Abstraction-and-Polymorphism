#import necessary packages
from abc import ABC, abstractmethod

class Animal(ABC):
    # abstract method
    # should be implemented by all sub-classes
    def move(self):
        pass

#Sub classes/Child Classes
class Human(Animal):
    def move(self):
        print("I can walk & run")

class Snake(Animal):
    def move(self):
        print("I can crawl")

class Bird(Animal):
    def move(self):
        print("I can Fly")        

class Dog(Animal):
    def move(self):
        print("I can bark")

class Lion(Animal):
    def move(self):
        print("I can roar")

# Driver code
human = Human()
human.move()

snake = Snake()
snake.move()

bird = Bird()
bird.move()

dog = Dog()
dog.move()

lion = Lion()
lion.move()

print()

#Polymorphism
objects = [human,snake,bird,dog,lion]
for i in objects:
    i.move()