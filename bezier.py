from OpenGL.GL import *


# This function draws a Bezier curve
# Used for: smooth curve drawing
# Real world use: animation and font design
def draw_bezier_curve():

    glColor3f(1, 1, 1)

    glBegin(GL_LINE_STRIP)

    for t in range(101):

        t = t / 100

        x = ((1 - t) ** 3) * (-600) + \
            3 * ((1 - t) ** 2) * t * (-200) + \
            3 * (1 - t) * (t ** 2) * 200 + \
            (t ** 3) * 600

        y = ((1 - t) ** 3) * 100 + \
            3 * ((1 - t) ** 2) * t * 300 + \
            3 * (1 - t) * (t ** 2) * -100 + \
            (t ** 3) * 100

        glVertex2f(x, y)

    glEnd()