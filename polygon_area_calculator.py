class Polygon: 
    def area(self):
        pass 

class square:
    def __init__(self, side):
        self.side = side
    
    def area(self): 
        return self.side ** 2

class rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width 

transformation1 = square(4)
transformation2 = rectangle(5, 3)

print(f"Area of square: {transformation1.area()}")
print(f"Area of rectangle: {transformation2.area()}")
