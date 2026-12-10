import math

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print("Area of the circle:", area)

r = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(r)
