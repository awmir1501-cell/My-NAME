import turtle

t = turtle.Turtle()
s=turtle.Screen()
t.speed(8)
t.pensize(10)
t.color("purple")
s.bgcolor("black")


def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


move(-500, 0)


t.left(75)
t.forward(120)
t.right(150)
t.forward(120)
t.backward(60)
t.left(75)
t.backward(40)

move(-420, 0)


t.setheading(90)
t.forward(120)
t.right(90)
t.circle(-30, 180)
t.right(180)
t.circle(-30, 180)

move(-370, 0)


t.setheading(90)
t.forward(120)
t.right(90)
t.circle(-60, 180)

move(-300,115)


t.setheading(270)
t.forward(90)
t.circle(30, 180)
t.forward(90)

move(-220, 0)


t.setheading(90)
t.forward(120)
t.backward(120)
t.right(90)
t.forward(60)

move(-80, 0)
move(-120,120)

t.setheading(270)
t.forward(120)
t.left(150)
t.forward(120)
t.right(120)
t.forward(120)
t.left(150)
t.forward(120)

move(10, 0)


t.setheading(75)
t.forward(120)
t.right(150)
t.forward(120)
t.backward(60)
t.right(75)
t.forward(40)

move(90, 0)


t.setheading(90)
t.forward(120)
t.backward(60)
t.right(90)
t.forward(50)
t.left(90)
t.forward(60)
t.backward(120)

move(170, 0)


t.setheading(90)
t.forward(120)

move(200, 0)


t.setheading(90)
t.forward(120)
t.right(90)
t.circle(-60, 180)


move(290, 0)


t.setheading(90)
t.forward(120)
t.right(135)
t.forward(85)
t.left(90)
t.forward(85)
t.right(135)
t.forward(120)

move(430, 0)

# ---- I ----
t.setheading(90)
t.forward(120)

move(450, 0)


t.setheading(90)
t.forward(120)
t.right(90)
t.circle(-30, 180)
t.left(135)
t.forward(85)

turtle.done()