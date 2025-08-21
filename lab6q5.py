class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Employee(Person):
    def __init__(self,name,age,employee_id,salary):
        super().__init__(name,age)
        self.employee_id=employee_id
        self.salary=salary
    def display_employee(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Employee ID:",self.employee_id)
        print("Salary:",self.salary)
e=Employee("John",25,4864,120000)
e.display_employee()
