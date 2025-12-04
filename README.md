This project is for final, it a project about delivery.
Summary
The project tell about the order who is customer what item who is the driver and tell the status
Features - class Person : have a introduce
           class Customer : return a new DeliveryOrder
           class Driver: tell us who is driver by useing what vehicle
           class DeliveryOrder - show summary of order who is customer who is driver what is item and status
How to run - you choose to make 2 customer item and 1 driver 
            and you can run it
structure - Class Person
            Attributes: name
            Method: introduce()

            Class Customer(Person)
            Additional attribute: address
            Method: place_order(item) →
            returns a new DeliveryOrder object for the given item

            Class Driver (inherits from Person)
            Additional attribute: vehicle
            Method: deliver(order)
                    final(order)

            Class DeliveryOrder
            Attributes:customer
                        item
                        status

            Methods:assign_driver(driver)
