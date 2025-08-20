import turtle 
screen = turtle.Screen()
screen.bgcolor("lightblue")
pen = turtle.Turtle()
sides=8
angle= 360/sides
for i in range(sides):
    pen.forward(100)
    pen.right(angle)


turtle.done()