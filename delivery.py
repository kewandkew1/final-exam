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
    def __init__(self,name,vehicle,customer):
        super().__init__(name)
        self.vehicle = vehicle
        self.customer = customer

    def deliver(self,order):
        print(f'{self.name} is  delivering {order} to {self.customer.name} using {self.vehicle}.')
    
    def final(self,order):
        print(f'Order for {order} → delivered')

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

i = 0
ls = []
while i<3:    
    if i < 2:
        name = input("Enter your name: ")
        ad = input("Enter your address: ")
        item = input('Enter your item: ')
        ls.append([name,ad,item])
        i += 1
    else:
        name = input('Enter your name: ')
        vehicle = input("Enter your Vehicle: ")
        ls.append([name,vehicle])
        i += 1
    

c1 = Customer(ls[0][0],ls[0][1])
c2 = Customer(ls[1][0],ls[0][1])
d1 = Driver(ls[2][0],ls[2][1],c1)
d2 = Driver(ls[2][0],ls[2][1],c2)
order1 = DeliveryOrder(c1,ls[0][2])
order2 = DeliveryOrder(c2,ls[1][2])
c1.introduce()
c2.introduce()
d1.introduce()
print()
order1.assign_driver(ls[2][0])
print(order1.summary())
print()
order2.assign_driver(ls[2][0])
print(order2.summary())
print()
d1.deliver(ls[0][2])
d1.deliver(ls[1][2])
print()
print('Final Status:')
d1.final(ls[0][2])
d2.final(ls[1][2])

'''
c1 = Customer('Alice','ku')
c2 = Customer('Bob','ku')
d1 = Driver('David','motorcycle',c1)
d2 = Driver('David','motorcycle',c2)
order1 = DeliveryOrder(c1,'labtop')
order2 = DeliveryOrder(c2,'phone')
c1.introduce()
c2.introduce()
d1.introduce()
print()
order1.assign_driver('David')
print(order1.summary())
print()
order2.assign_driver('David')
print(order2.summary())
print()
d1.deliver('labtop')
d1.deliver('phone')
print()
print('Final Status:')
d1.final('labtop')
d2.final('phone')
'''