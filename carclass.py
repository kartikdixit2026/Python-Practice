class car:
    def __init__(self,company,varient,price):
        self.company=company
        self.model=varient
        self.price=price

    def display(self):
        print(f"car: company->{self.company}, model->{self.model}, price->{self.price}")

    def priceupdate(self,new_price):
        self.price=new_price

car1=car("toyota","fortuner",5000000)
car2=car("mahindra","thar",2000000)
car3=car("mahindra","scorpioN",5000000)
car4=car("tata","nexonEV",2000000)
car5=car("tata","safari",2000000)

car1.display()
car2.display()
car3.display()
car4.display()
car5.display()

car1.priceupdate(5500000)
car1.display()