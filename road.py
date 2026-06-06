from OpenGL.GL import *


# This function draws the road
# Used for: city scene
# Real world use: Google Maps and racing games
def draw_road():

    glColor3f(0.2, 0.2, 0.2)

    glBegin(GL_QUADS)

    glVertex2f(-800, -150)
    glVertex2f(800, -150)
    glVertex2f(800, -400)
    glVertex2f(-800, -400)

    glEnd()

    # Road white lines
    glColor3f(1, 1, 1)

    for i in range(-750, 800, 120):

        glBegin(GL_QUADS)

        glVertex2f(i, -260)
        glVertex2f(i + 60, -260)
        glVertex2f(i + 60, -280)
        glVertex2f(i, -280)

        glEnd()