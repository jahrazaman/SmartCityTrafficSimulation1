from OpenGL.GL import *
from math import *
import settings


# Draw circle
# Used for: wheels
def draw_circle(x, y, radius, r, g, b):

    glColor3f(r, g, b)

    glBegin(GL_POLYGON)

    for i in range(100):

        angle = 2 * pi * i / 100

        dx = radius * cos(angle)
        dy = radius * sin(angle)

        glVertex2f(x + dx, y + dy)

    glEnd()


# Draw first car
def draw_car():

    glPushMatrix()

    glTranslatef(settings.car_x, 0, 0)

    # Blue car
    glColor3f(0, 0, 1)

    glBegin(GL_QUADS)

    glVertex2f(-80, -180)
    glVertex2f(80, -180)
    glVertex2f(80, -260)
    glVertex2f(-80, -260)

    glEnd()

    # Upper part
    glColor3f(0, 0.3, 1)

    glBegin(GL_QUADS)

    glVertex2f(-40, -120)
    glVertex2f(40, -120)
    glVertex2f(70, -180)
    glVertex2f(-70, -180)

    glEnd()

    # Wheels
    draw_circle(-50, -260, 20, 0, 0, 0)

    draw_circle(50, -260, 20, 0, 0, 0)

    glPopMatrix()


# Draw second car
def draw_second_car():

    glPushMatrix()

    glTranslatef(settings.car2_x, 0, 0)

    # Green car
    glColor3f(0, 1, 0)

    glBegin(GL_QUADS)

    glVertex2f(-80, -60)
    glVertex2f(80, -60)
    glVertex2f(80, -140)
    glVertex2f(-80, -140)

    glEnd()

    # Upper body
    glColor3f(0, 0.7, 0)

    glBegin(GL_QUADS)

    glVertex2f(-40, 0)
    glVertex2f(40, 0)
    glVertex2f(70, -60)
    glVertex2f(-70, -60)

    glEnd()

    # Wheels
    draw_circle(-50, -140, 20, 0, 0, 0)

    draw_circle(50, -140, 20, 0, 0, 0)

    glPopMatrix()