from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

import settings

from road import draw_road
from building import draw_buildings
from tree import draw_tree
from car import draw_car, draw_second_car
from sky import draw_sun_moon
from bezier import draw_bezier_curve
from animation import update
from keyboard import keyboard
from traffic_signal import draw_signal


# Display all objects
def display():

    # Night mode
    if settings.night_mode:

        glClearColor(0.05, 0.05, 0.1, 1)

    # Day mode
    else:

        glClearColor(0.5, 0.8, 1, 1)

    glClear(GL_COLOR_BUFFER_BIT)

    draw_sun_moon()

    draw_buildings()

    draw_road()

    draw_tree(-500)
    draw_tree(-300)
    draw_tree(250)
    draw_tree(500)

    draw_bezier_curve()

    # Cars
    draw_car()

    draw_second_car()

    # Traffic signal
    draw_signal()

    glutSwapBuffers()


# Initialize screen
def init():

    glMatrixMode(GL_PROJECTION)

    glLoadIdentity()

    gluOrtho2D(-800, 800, -500, 500)


# Main function

glutInit()

glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)

glutInitWindowSize(1200, 700)

glutCreateWindow(b"Future City Traffic System")

init()

glutDisplayFunc(display)

glutKeyboardFunc(keyboard)

glutTimerFunc(16, update, 0)

glutMainLoop()