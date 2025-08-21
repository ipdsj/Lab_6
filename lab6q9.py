class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Address:
    def __init__(self,street,city,zipcode):
        self.street=street
        self.city=city
        self.zipcode=zipcode
class Contact:
    def __init__(self,person,address):
        self.person=person
        self.address=address
    def display_contact(self):
        print("---- Contact Details ----")
        print(f"Name: {self.person.name}")
        print(f"Age: {self.person.age}")
        print(f"Street: {self.address.street}")
        print(f"City: {self.address.city}")
        print(f"Zipcode: {self.address.zipcode}")
p1=Person("Peter","40")
a1=Address("Spooner St","Quahog","02862")
c1=Contact(p1,a1)
c1.display_contact()