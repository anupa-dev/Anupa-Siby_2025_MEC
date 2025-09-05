import turtle

s=turtle.Screen()
s.bgcolor('white')
s.title('Pookkalam 2K25')
t=turtle.Turtle()
s.setup(800, 800)
t.speed(0)

def circ(a,b):
    t.up()
    t.sety(-a)
    t.down()
    t.color(b)
    t.begin_fill()
    t.circle(a)
    t.end_fill()

def poly(a,b):
    t.up()
    t.sety(-a)
    t.down()
    t.color(b)
    t.begin_fill()
    t.circle(a,360,4)
    t.end_fill()

def mandala(a,b,c,d,e):
    t.color(a)
    for i in range(b):
        t.up()
        t.home()
        t.setheading(i*c)   
        t.forward(d)          
        t.down()
        t.begin_fill()
        t.circle(e)     
        t.end_fill()

circ(250,'green')
circ(230,'orange')
circ(210,'yellow')
poly(210,'green')
circ(160,'white')

mandala('orange',80,5,150,15)
mandala('red',20,20,80,30)
mandala('pink',50,8,85,10)
mandala('purple',15,45,20,12)
mandala('orange',25,15,255,10)
mandala('magenta',70,5,10,5)

t.hideturtle()
turtle.done()




