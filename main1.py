class Rectangle():
    def __init__(self, l, w):
        self.length = l
        self.width  = w

    def rectangle_area(self):
        return self.length*self.width
    
newRectangle = Rectangle(12, 10)
print("Dimension of Rectangle - Length : %d Width :%d" % (newRectangle.length,newRectangle.width))
print("Area of Rectangle  :", newRectangle.rectangle_area())
Rectangle2 = Rectangle(40, 55)
print("Dimension of Rectangle - Length : %d Width :%d" % (Rectangle2.length,Rectangle2.width))
print("Area of Rectangle  :", Rectangle2.rectangle_area())
