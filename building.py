from OpenGL.GL import *


# This function draws buildings
# Used for: smart city environment
# Real world use: city simulation software
def draw_buildings():

    positions = [-700, -450, -200, 100, 350, 600]

    heights = [350, 280, 420, 300, 390, 250]

    for i in range(len(positions)):

        x = positions[i]

        h = heights[i]

        # Building color
        glColor3f(0.5, 0.5, 0.8)

        glBegin(GL_QUADS)

        glVertex2f(x, -150)
        glVertex2f(x + 120, -150)
        glVertex2f(x + 120, h)
        glVertex2f(x, h)

        glEnd()

        # Windows
        glColor3f(1, 1, 0)

        for row in range(-100, h - 20, 50):

            for col in range(x + 20, x + 100, 35):

                glBegin(GL_QUADS)

                glVertex2f(col, row)
                glVertex2f(col + 15, row)
                glVertex2f(col + 15, row + 20)
                glVertex2f(col, row + 20)

                glEnd()