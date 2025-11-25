import math
class circle:
    def __init__(self,rad):
        self.rad=rad
        self.pi=math.pi
    def area(self):
        print(math.pi*self.rad*self.rad)
    def circumference(self):
        print(math.pi*self.rad*2)
rad=int(input("what is the radius of your circle?"))
a=circle(rad)
print(a.area(),a.circumference())
print("the area and circumference of your circle is above respectively")