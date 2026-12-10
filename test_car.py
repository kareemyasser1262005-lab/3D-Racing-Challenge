
import pygame
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

from car_model import CarModel


pygame.init()

display = (1000, 700)

pygame.display.set_mode(
    display,
    DOUBLEBUF | OPENGL
)

pygame.display.set_caption("Porsche 3D Model Test")

glEnable(GL_DEPTH_TEST)

glEnable(GL_LIGHTING)
glEnable(GL_LIGHT0)

glEnable(GL_COLOR_MATERIAL)

glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

glLightfv(GL_LIGHT0, GL_POSITION, (5, 8, 10, 1))
glLightfv(GL_LIGHT0, GL_DIFFUSE, (1, 1, 1, 1))

glClearColor(0.12, 0.15, 0.20, 1)

glMatrixMode(GL_PROJECTION)
glLoadIdentity()

gluPerspective(45, display[0] / display[1], 0.1, 100)

glMatrixMode(GL_MODELVIEW)

car = CarModel("models/free_1975_porsche_911_930_turbo.glb")

clock = pygame.time.Clock()

rotation = 0

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    rotation += 3.0

    if keys[K_LEFT]:
        rotation -= 1

    if keys[K_RIGHT]:
        rotation += 1

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glLoadIdentity()

    gluLookAt(
        0, 2.5, 4.5,
        0, 0.5, 0,
        0, 1, 0
    )

    glRotatef(rotation, 0, 1, 0)

    car.draw()

    pygame.display.flip()

    clock.tick(30)

pygame.quit()
