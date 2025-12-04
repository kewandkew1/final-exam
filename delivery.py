class Person:
    def __init__(self,name):
        self.name = name

    def introduce(self):
        print(f"Hi, I'm {self.name}")

class Customer(Person):
    def __init__(self,name,address):
        super().__init__(name)
        self.address = address
    
    def place_order(self,item):
        return DeliveryOrder(self.name,item)


class Driver(Person):
    def __init__(self,name,vehicle):
        super().__init__(name)
        self.vehicle = vehicle

    def deliver(self,order):
        print(f'{self.name} is  delivering {self.item} to <customer_name> using {self.vehicle}.')

class DeliveryOrder:
    def __init__(self,customer,item,status = 'preparing'):
        self.customer = customer
        self.item = item
        self.status = status

    def assign_driver(self,driver):
        self.driver = driver
        return self.driver

    def summary(self):
        return f"Order Summary:\nItem: {self.item}\nCustomer: {self.customer.name}\nStatus: {self.status}\nDriver: {self.driver}"
    

c1 = Customer('Alice','ku')
c2 = Customer('Bob','ku')
d1 = Driver('David','motorcycle')
c1.introduce()
c2.introduce()
d1.introduce()
print()
