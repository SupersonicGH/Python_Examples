# Justin Ford
# Travel Stamps
# BR04
# July 15, 2025

#Importing turtle
import turtle

#Function that draws a crown
def justinford_entry(x, y, scale):
    #Sets initial heading
    turtle.setheading(0)

# Sends turtle to starting position
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()

# Makes the crown body blue
    turtle.color("blue")
    turtle.begin_fill()

#Draws initial base of crown
    turtle.forward(150*scale)
    turtle.left(90)
    turtle.forward(140*scale)
    turtle.left(155)

# Draws spikes on crown and fills in base color
    for i in range(2):
        turtle.forward(88*scale)
        turtle.right(130)
        turtle.forward(88*scale)
        turtle.left(130)
    turtle.setheading(0)
    turtle.end_fill()

# Draws  cricles on top of crown spikes
    for c in range(3):
        turtle.circle(10*scale)
        turtle.penup()
        turtle.forward(75*scale)
        turtle.pendown()
    
# Jonathan Pyne, Section BR04
def jonathanpyne_entry(x, y, scale):
    turtle.speed(0)  
    turtle.penup()
    turtle.goto(x, y)
    turtle.setheading(0)  
 
    # Draw sun rays using a loop
    for i in range(12):  
        turtle.penup()
        turtle.goto(x, y)
        turtle.setheading(i * 30)  
        turtle.forward(20 * scale)
        turtle.pendown()
        turtle.forward(10 * scale)
 
    # Draw the sun's center (a filled circle) on top of the rays
    turtle.penup()
    turtle.goto(x, y - 20* scale)
    turtle.setheading(0)
    turtle.pendown()
    turtle.begin_fill()
    turtle.circle(20 * scale)
    turtle.end_fill()

# Enzo Krulis, Section: B001
def enzokrulis_entry(x,y,scale):
    # #Define border
    # box = turtle.Turtle()
    # box.goto(x-75,y-75)
    # box.fd(150)
    # box.lt(90)
    # box.fd(150)
    # box.lt(90)
    # box.fd(150)
    # box.lt(90)
    # box.fd(150)
    # box.lt(90)

    
    caliper = turtle.Turtle()
    #Assumes pen is left down and centers turtle at x and y
    caliper.penup()
    caliper.goto(x,y)
    caliper.setheading(180)
    caliper.speed(10)
    

    
    #Caliper

    caliper.fd(50*scale)
    caliper.rt(90)
    caliper.fd(50*scale)
    caliper.pendown()
        #left minor jaw
    caliper.lt(60)
    caliper.fd(20*scale)
    caliper.rt(120)
    caliper.fd(20*scale)
    caliper.rt(30)
    caliper.fd(25*scale)
        #right major jaw
    caliper.rt(30)
    caliper.fd(40*scale)
    caliper.rt(120)
    caliper.fd(40*scale)
    caliper.lt(60)

        #body
    caliper.fd(100*scale)
    caliper.rt(90)
    caliper.fd(25*scale)
    caliper.rt(90)
    caliper.fd(120*scale)

        #Caliper Detail

        #left minor jaw
    caliper.penup()
    caliper.fd(10*scale)
    caliper.lt(90)
    caliper.pendown()
    caliper.fd(18*scale)
    caliper.fd(-18*scale)
    caliper.lt(90)
    caliper.penup()
        #right major jaw
    caliper.fd(10*scale)
    caliper.lt(90)
    caliper.fd(25*scale)
    caliper.pendown()
    caliper.fd(36*scale)
    caliper.penup()
    caliper.fd(-61*scale)
    caliper.lt(90)
    caliper.fd(20*scale)
    caliper.rt(90)

        #Measurement marks (for-loop)
    for i in range(140):
        if (i%5==0):
            caliper.setheading(0)
            caliper.pendown()
            caliper.fd(10*scale)
            caliper.penup()
            caliper.fd(-10*scale)
            caliper.setheading(270)
            caliper.fd(1*scale)
        elif (i%5==3):
            caliper.setheading(0)
            caliper.pendown()
            caliper.fd(5*scale)
            caliper.penup()
            caliper.fd(-5*scale)
            caliper.setheading(270)
            caliper.fd(1*scale)
        else:
            caliper.setheading(270)
            caliper.pendown()
            caliper.fd(1*scale)
            caliper.penup()
    caliper.penup()
    caliper.goto(300,300)
    

    #Micrometer
    micrometer = turtle.Turtle()
        #Reset to Center For Micrometer
    micrometer.penup()
    micrometer.goto(x,y)
    micrometer.setheading(0)
    micrometer.speed(10)

    #Sets Start Position
    micrometer.fd(13*scale)
    micrometer.lt(90)
    micrometer.fd(20*scale)
    micrometer.pendown()
    micrometer.fd(20*scale)
        #Thimble
    micrometer.rt(90)
    micrometer.fd(4*scale)
    micrometer.lt(90)
    micrometer.fd(30*scale)
    micrometer.rt(90)
            #deets on top
    micrometer.fd(15*scale)
            #Measurement Markers (for-loop)
    for i in range(5):
        micrometer.setheading(270)
        micrometer.fd(4*scale)
        micrometer.fd(-4*scale)
        micrometer.setheading(0)
        micrometer.fd(-3*scale)
            #long line
    micrometer.fd(7*scale)
    micrometer.rt(90)
    micrometer.fd(10*scale)
    micrometer.fd(-10*scale)
    micrometer.lt(90)
    micrometer.fd(8*scale)

        #Thimble
    micrometer.rt(90)
    micrometer.fd(30*scale)
    micrometer.left(90)
    micrometer.fd(-15*scale)
        #Body
    micrometer.fd(35*scale)
    micrometer.circle(-20*scale,90)
    micrometer.fd(60*scale)
    micrometer.circle(-20*scale,90)
    micrometer.fd(19*scale)
    micrometer.circle(-20*scale,90)
        #anvil bottom
    micrometer.rt(90)
    micrometer.fd(9*scale)
    micrometer.lt(90)
    micrometer.fd(8*scale)
    micrometer.rt(90)
    micrometer.fd(8*scale)
    micrometer.rt(90)
    micrometer.fd(8*scale)
    micrometer.lt(90)
    micrometer.fd(-8*scale)

        #interior body
    micrometer.fd(20*scale)
    micrometer.circle(5*scale,90)
    micrometer.fd(50*scale)
    micrometer.circle(5*scale,90)
    micrometer.fd(12*scale)
        #Anvil Top
    micrometer.lt(90)
    micrometer.fd(8*scale)
    micrometer.rt(90)
    micrometer.fd(8*scale)
    micrometer.rt(90)
    micrometer.fd(8*scale)
    micrometer.lt(90)

        #interior body
    micrometer.fd(-8*scale)
    micrometer.fd(18*scale)
    micrometer.penup()
    micrometer.goto(300,300)
    
# Main function that sets drawing position
def main():

    justinford_entry(0, 100, 1)
    justinford_entry(0, -250, 1)
    jonathanpyne_entry(-300, -75, 1)
    jonathanpyne_entry(-300, 60, 1)
    enzokrulis_entry(300, 50, 1)
    enzokrulis_entry(300, -100, 1)

main()
