from abc import ABC, abstractmethod

class Animal(ABC):
  def __init__(self, name):
    self.name = name
  
  @abstractmethod
  def sound(self):
    pass

class Cat(Animal):
  def sound(self):
    return "Meong"

class Dog(Animal):
  def sound(self):
    return "Guk guk"

def introduce(animal: Animal):
  print(f"{animal.name} berbunyi: {animal.sound()}")
  