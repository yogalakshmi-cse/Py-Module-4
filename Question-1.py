# Classes and Objects in Python: Calculate the Area of a Circle

import math

class cse:
    def mech(self, r):
        area = math.pi * r ** 2
        return area

radius = float(input("Enter the radius of the circle: "))
obj = cse()
print("Area of the circle:", round(obj.mech(radius), 2))
