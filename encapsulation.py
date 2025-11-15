class car:
    def __init__(self,brand,model,price):
        self.brand=brand
        self._model=model
        self.__price=price

    def car_info(self):
        print(f"{self.brand} has model{self._model} and its price is {self.__price}")    

    def get_price(self):
        return self.__price
    
    def set_price(self,newprice):
        if newprice>0:
            self.__price=newprice
        else:
            print("it is an valid value")

c=car("toyota",2007,100000000000)

c.car_info()

print(c.brand)
print(c._model)
print(c.get_price())
c.set_price(300000000)
c.car_info()
print(c.get_price())
