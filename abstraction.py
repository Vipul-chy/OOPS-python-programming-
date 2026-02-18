from abc import ABC,abstractmethod


class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class lion(Animal):
    def make_sound(self):
        print("roar")

class cow(Animal):
    def make_sound(self):
        print("moo")


lion=lion()
lion.make_sound() 

cow=cow()
cow.make_sound()       


