class Laptop:
    def __init__(self, brand, model, price): # constructor with 3 parameters
        self.brand=brand # assign brand to instance variable
        self.model=model # assign model to instance variable
        self.price=price # assign price to instance variable
# create an object of class Laptop
lptp = Laptop("HP", "BS100tx", 768000) 
# accessing and printing object attributes
print(lptp.brand)
print(lptp.model)
print(lptp.price)