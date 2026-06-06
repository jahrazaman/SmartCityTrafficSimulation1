from OpenGL.GLUT import *
import settings


# This function handles keyboard input
# Used for: user interaction
# Real world use: games and GUI software
def keyboard(key, x, y):

    # Night mode
    if key == b'n':

        settings.night_mode = True

    # Day mode
    elif key == b'd':

        settings.night_mode = False

    glutPostRedisplay()