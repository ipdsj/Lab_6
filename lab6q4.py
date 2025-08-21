import math
class Shape:
    def area(self):
        """To be overridden"""
class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length*self.breadth
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return math.pi*self.radius*self.radius
r=Rectangle(10,20)
c=Circle(5)
print(f"Area of rectangle is {r.area()} and area of circle is {c.area():.3f}")
