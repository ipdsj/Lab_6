class Student:
    def __init__(self,name,roll_number,marks):
        self.name=name
        self.roll_number=roll_number
        self.marks=marks
    def display_info(self):
        print("Name:",self.name)
        print("Roll number:",self.roll_number)
        print("Marks:",self.marks)
s1=Student("David",29,50)
s1.display_info()