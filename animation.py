from OpenGL.GLUT import *
import settings


# Time counter
counter = 0


# Animate cars and signal
def update(value):

    global counter

    counter += 1


    # SIGNAL TIMING

    # Change signal every 50 frames

    if counter >= 50:

        if settings.signal_state == 0:
            settings.signal_state = 1

        else:
            settings.signal_state = 0

        counter = 0


    # MOVE CARS ONLY ON GREEN


    if settings.signal_state == 1:

        # First car
        settings.car_x += 16

        if settings.car_x > 900:
            settings.car_x = -900

        # Second car
        settings.car2_x -= 12

        if settings.car2_x < -900:
            settings.car2_x = 900

    glutPostRedisplay()

    glutTimerFunc(100, update, 0)