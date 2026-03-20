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
    


# Main function that sets drawing position
def main():

    justinford_entry(50, 90, 1)
    justinford_entry(-300 75, 1)

main()
