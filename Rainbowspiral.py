import turtle

t = turtle.Turtle()
s = turtle.Screen()
colors = ['red', 'blue', 'yellow', 'purple', 'orange', 'green']
s.bgcolor = ('black')
t.speed = ('fastest')
t.hideturtle()
while True:
    for a in range(200):
        t.pencolor(colors[a%len(colors)])
        t.width(a/100 + 1)
        t.forward(a)
        t.left(59)
    t.right(239)
    for a in range(200, 0, -1):
        t.pencolor('black')
        t.width(a/100 + 7)
        t.forward(a)
        t.right(59)