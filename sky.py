from OpenGL.GL import *
from math import *
import settings


# This function draws a circle
# Used for: sun and moon
def draw_circle(x, y, radius, r, g, b):

    glColor3f(r, g, b)

    glBegin(GL_POLYGON)

    for i in range(100):

        angle = 2 * pi * i / 100

        dx = radius * cos(angle)
        dy = radius * sin(angle)

        glVertex2f(x + dx, y + dy)

    glEnd()


# This function draws sun or moon
# Used for: day and night mode
# Real world use: simulation software
def draw_sun_moon():

    # Night mode
    if settings.night_mode:

        draw_circle(550, 350, 50, 1, 1, 1)

    # Day mode
    else:

        draw_circle(550, 350, 50, 1, 1, 0)