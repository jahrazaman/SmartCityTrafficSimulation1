from OpenGL.GL import *
from math import pi, cos, sin
import settings


# Draw circle
def draw_circle(x, y, radius, r, g, b):

    glColor3f(r, g, b)

    glBegin(GL_POLYGON)

    for i in range(100):

        angle = 2 * pi * i / 100

        dx = radius * cos(angle)
        dy = radius * sin(angle)

        glVertex2f(x + dx, y + dy)

    glEnd()


# Draw traffic signal
def draw_signal():

    # Pole
    glColor3f(0.3, 0.3, 0.3)

    glBegin(GL_QUADS)

    glVertex2f(250, -150)
    glVertex2f(270, -150)
    glVertex2f(270, 100)
    glVertex2f(250, 100)

    glEnd()

    # Signal box
    glColor3f(0, 0, 0)

    glBegin(GL_QUADS)

    glVertex2f(220, 100)
    glVertex2f(300, 100)
    glVertex2f(300, 250)
    glVertex2f(220, 250)

    glEnd()

    # Red light
    if settings.signal_state == 0:
        draw_circle(260, 210, 20, 1, 0, 0)

    else:
        draw_circle(260, 210, 20, 0.3, 0, 0)

    # Green light
    if settings.signal_state == 1:
        draw_circle(260, 140, 20, 0, 1, 0)

    else:
        draw_circle(260, 140, 20, 0, 0.3, 0)