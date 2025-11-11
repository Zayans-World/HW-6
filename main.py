import turtle

turtle.Screen().bgcolor("Orange")

sc = turtle.Screen()
sc.setup(800, 600)

turtle.title("Welcome to Turtle Window")

board = turtle.Turtle()
#Triangle
for i in range(3):
    board.forward(100)
    board.left(120)

board.penup()
board.forward(100)
board.pendown()
#Rectangle
for i in range(2):
    board.forward(200)
    board.left(90)
    board.forward(100)
    board.left(90)

board.penup()
board.forward(300)
board.pendown()
#Rectangle
for i in range(6):
    board.forward(100)
    board.left(60)


