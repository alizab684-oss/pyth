"""

class car:

    def __init__(self,brand):
        self.brand=brand

    def start_engine(self):
        print(f"{self.brand}'s has been started")

#child class 1
class bmw(car):
    def start_engine(self):
        print(f"{self.brand}'s has been started")

#child class 2
class kia(car):
    def start_engine(self):
        print(f"{self.brand}'s has been started")

#child class 3 
class toyota(car):
    def start_engine(self):
        print(f"{self.brand}'s has been started")

#child class 4
class suzuki(car):            
    def start_engine(self):
        print(f"{self.brand}'s has been started")

cars=[car("ferrari"),bmw("bmw"),kia("kia sportage"),toyota("toyota"),suzuki("suzuki")]                      

for car in cars:
    car.start_engine()


    """




#overloading concept in polymorphism


class Calculator:
    def add(self, *args):
        return max(args)

calc = Calculator()
print(calc.add(2, 3))             
print(calc.add(1, 2, 3, 4, 5))    
