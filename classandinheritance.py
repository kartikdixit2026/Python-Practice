
#class and inheritance 

class vehicle:
    def __init__(self,company,variant,price):
        self.company=company
        self.variant=variant
        self.price=price

    def display(self):
        print(f"vehicle: company-{self.company} variant-{self.variant} price-{self.price}")

    def vehiclefunction(self):
        print("random vehicle reserved function")

class _2wheeler(vehicle):
    def __init__(self,company,variant,price):
        super().__init__(company,variant,price)
    def _2wheelerfunction(self):
        print("random 2 wheeler reserved function")


class _4wheeler(vehicle):
    def __init__(self,company,variant,price):
        super().__init__(company,variant,price)
    def _4wheelerfunction(self):
        print("random 4 wheeler reserved function")


vehicle1=vehicle("mahindra","scorioN",50000000)
vehicle2=_4wheeler("toyota","fortuner",5000000)
vehicle3=_2wheeler("activa","5G","1000000")

vehicle1.display()
vehicle2.display()
vehicle3.display()

vehicle1.vehiclefunction()    #will work 
vehicle2.vehiclefunction()    #will work
vehicle3.vehiclefunction()    #will work 

vehicle2._4wheelerfunction()  #will work
vehicle3._2wheelerfunction()  #will work






    