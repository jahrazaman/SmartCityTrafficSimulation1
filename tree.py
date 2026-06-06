from OpenGL.GL import *
from math import *


# This function draws a circle
# Used for: tree leaves
def draw_circle(x, y, radius, r, g, b):

    glColor3f(r, g, b)

    glBegin(GL_POLYGON)

    for i in range(100):

        angle = 2 * pi * i / 100

        dx = radius * cos(angle)
        dy = radius * sin(angle)

        glVertex2f(x + dx, y + dy)

    glEnd()


# This function draws a tree
# Used for: environment decoration
# Real world use: games and animation
def draw_tree(x):

    # Tree trunk
    glColor3f(0.5, 0.2, 0)

    glBegin(GL_QUADS)

    glVertex2f(x, -150)
    glVertex2f(x + 20, -150)
    glVertex2f(x + 20, -50)
    glVertex2f(x, -50)

    glEnd()

    # Tree leaves
    draw_circle(x + 10, 0, 40, 0, 0.8, 0)