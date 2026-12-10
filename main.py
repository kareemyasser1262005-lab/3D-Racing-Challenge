
import pygame
import random
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

from car_model import CarModel


WIDTH = 1200
HEIGHT = 800

def draw_sky():

    glPushAttrib(GL_ENABLE_BIT | GL_CURRENT_BIT)

    # Disable depth testing for background
    glDisable(GL_DEPTH_TEST)

    # Setup 2D projection
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()

    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    # Draw gradient sky
    glBegin(GL_QUADS)

    # Bottom - Light blue near horizon
    glColor3f(0.48, 0.78, 0.98)
    glVertex2f(0, 0)
    glVertex2f(WIDTH, 0)

    # Top - Deeper blue
    glColor3f(0.08, 0.35, 0.72)
    glVertex2f(WIDTH, HEIGHT)
    glVertex2f(0, HEIGHT)

    glEnd()

    # Restore matrices
    glPopMatrix()

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()

    glMatrixMode(GL_MODELVIEW)

    glPopAttrib()

def setup_camera(shake_x=0.0, shake_y=0.0, player_x=0.0):

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(60, WIDTH / HEIGHT, 0.1, 200.0)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Smooth camera follow
    camera_x = player_x * 0.35

    gluLookAt(
        camera_x + shake_x,
        4 + shake_y,
        10,

        camera_x + shake_x,
        0.5 + shake_y,
        -20,

        0, 1, 0
    )


def create_road_texture():

    texture_surface = pygame.Surface((128, 128))

    # Create realistic asphalt grain
    for y in range(128):
        for x in range(128):

            shade = random.randint(35, 55)

            # Small darker asphalt details
            if random.random() < 0.08:
                shade = random.randint(20, 32)

            texture_surface.set_at(
                (x, y),
                (shade, shade, shade)
            )

    texture_data = pygame.image.tostring(
        texture_surface,
        "RGB",
        True
    )

    texture_id = glGenTextures(1)

    glBindTexture(GL_TEXTURE_2D, texture_id)

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_MIN_FILTER,
        GL_LINEAR
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_MAG_FILTER,
        GL_LINEAR
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_WRAP_S,
        GL_REPEAT
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_WRAP_T,
        GL_REPEAT
    )

    glTexImage2D(
        GL_TEXTURE_2D,
        0,
        GL_RGB,
        128,
        128,
        0,
        GL_RGB,
        GL_UNSIGNED_BYTE,
        texture_data
    )

    glBindTexture(GL_TEXTURE_2D, 0)

    return texture_id


def draw_road(road_offset, road_texture):

    
# Textured asphalt road
    glPushAttrib(
      GL_ENABLE_BIT |
      GL_TEXTURE_BIT |
      GL_CURRENT_BIT
    )

    glEnable(GL_TEXTURE_2D)

    glBindTexture(GL_TEXTURE_2D, road_texture)
  
    glColor3f(1.0, 1.0, 1.0)

    glBegin(GL_QUADS)

    glTexCoord2f(0, 0)
    glVertex3f(-5, 0, 20)

    glTexCoord2f(1, 0)
    glVertex3f(5, 0, 20)

    glTexCoord2f(1, 30)
    glVertex3f(5, 0, -100)

    glTexCoord2f(0, 30)
    glVertex3f(-5, 0, -100)
   
    glEnd()

    glBindTexture(GL_TEXTURE_2D, 0)

    glPopAttrib()


    # Road shoulders
    glColor3f(0.28, 0.28, 0.28)

    glBegin(GL_QUADS)

    # Left shoulder
    glVertex3f(-5.8, 0.005, 20)
    glVertex3f(-5, 0.005, 20)
    glVertex3f(-5, 0.005, -100)
    glVertex3f(-5.8, 0.005, -100)

    # Right shoulder
    glVertex3f(5, 0.005, 20)
    glVertex3f(5.8, 0.005, 20)
    glVertex3f(5.8, 0.005, -100)
    glVertex3f(5, 0.005, -100)

    glEnd()

    # Yellow road edge lines
    glColor3f(1.0, 0.8, 0.05)

    glBegin(GL_QUADS)

    # Left yellow line
    glVertex3f(-4.85, 0.02, 20)
    glVertex3f(-4.72, 0.02, 20)
    glVertex3f(-4.72, 0.02, -100)
    glVertex3f(-4.85, 0.02, -100)

    # Right yellow line
    glVertex3f(4.72, 0.02, 20)
    glVertex3f(4.85, 0.02, 20)
    glVertex3f(4.85, 0.02, -100)
    glVertex3f(4.72, 0.02, -100)

    glEnd()

    # Moving white lane markings
    glColor3f(0.95, 0.95, 0.95)

    for i in range(15):

        z = 15 - i * 8 - road_offset

        glBegin(GL_QUADS)

        # First lane marking
        glVertex3f(-1.7, 0.03, z)
        glVertex3f(-1.5, 0.03, z)
        glVertex3f(-1.5, 0.03, z - 4)
        glVertex3f(-1.7, 0.03, z - 4)

        # Second lane marking
        glVertex3f(1.5, 0.03, z)
        glVertex3f(1.7, 0.03, z)
        glVertex3f(1.7, 0.03, z - 4)
        glVertex3f(1.5, 0.03, z - 4)

        glEnd()


def draw_finish_line(distance_m):

    finish_distance = 1500.0
    remaining_distance = finish_distance - distance_m

    # Show finish line only when 150 meters or less remain
    if remaining_distance > 150 or remaining_distance < -1.5:
        return

    # Position the finish line in front of the player
    finish_z = 3 - remaining_distance

    square_width = 1.0
    square_length = 1.2

    # Draw black and white checkered squares
    for row in range(2):
        for col in range(10):

            if (row + col) % 2 == 0:
                glColor3f(1.0, 1.0, 1.0)
            else:
                glColor3f(0.02, 0.02, 0.02)

            x = -5 + col * square_width
            z = finish_z - row * square_length

            glBegin(GL_QUADS)

            glVertex3f(x, 0.045, z)
            glVertex3f(x + square_width, 0.045, z)
            glVertex3f(x + square_width, 0.045, z - square_length)
            glVertex3f(x, 0.045, z - square_length)

            glEnd()

def draw_finish_sign(distance_m):

    finish_distance = 1500.0
    remaining_distance = finish_distance - distance_m

    if remaining_distance > 150 or remaining_distance < -1.5:
        return

    finish_z = 3 - remaining_distance

    # Draw 3D box
    def draw_box(x1, x2, y1, y2, z1, z2, color):

        glColor3f(*color)

        glBegin(GL_QUADS)

        # Front
        glVertex3f(x1, y1, z2)
        glVertex3f(x2, y1, z2)
        glVertex3f(x2, y2, z2)
        glVertex3f(x1, y2, z2)

        # Back
        glVertex3f(x1, y1, z1)
        glVertex3f(x2, y1, z1)
        glVertex3f(x2, y2, z1)
        glVertex3f(x1, y2, z1)

        # Left
        glVertex3f(x1, y1, z1)
        glVertex3f(x1, y1, z2)
        glVertex3f(x1, y2, z2)
        glVertex3f(x1, y2, z1)

        # Right
        glVertex3f(x2, y1, z1)
        glVertex3f(x2, y1, z2)
        glVertex3f(x2, y2, z2)
        glVertex3f(x2, y2, z1)

        glEnd()

    # Left support
    draw_box(
        -5.4, -5.0, 0, 4.9,
        finish_z - 0.25, finish_z + 0.25,
        (0.15, 0.15, 0.18)
    )

    # Right support
    draw_box(
        5.0, 5.4, 0, 4.9,
        finish_z - 0.25, finish_z + 0.25,
        (0.15, 0.15, 0.18)
    )

    # Red top sign
    draw_box(
        -5.5, 5.5, 4.7, 5.4,
        finish_z - 0.25, finish_z + 0.25,
        (0.8, 0.02, 0.02)
    )

    # Create FINISH text texture once
    texture_id = getattr(draw_finish_sign, "texture", None)

    if texture_id is None:

        font = pygame.font.SysFont("Arial", 180, bold=True)

        text_surface = pygame.Surface(
            (1024, 256),
            pygame.SRCALPHA
        )

        text = font.render(
            "FINISH",
            True,
            (255, 255, 255)
        )

        text_x = (1024 - text.get_width()) // 2
        text_y = (256 - text.get_height()) // 2

        text_surface.blit(text, (text_x, text_y))

        texture_data = pygame.image.tostring(
            text_surface,
            "RGBA",
            True
        )

        texture_id = glGenTextures(1)

        glBindTexture(GL_TEXTURE_2D, texture_id)

        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_MIN_FILTER,
            GL_LINEAR
        )

        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_MAG_FILTER,
            GL_LINEAR
        )

        glTexImage2D(
            GL_TEXTURE_2D,
            0,
            GL_RGBA,
            1024,
            256,
            0,
            GL_RGBA,
            GL_UNSIGNED_BYTE,
            texture_data
        )

        glBindTexture(GL_TEXTURE_2D, 0)

        draw_finish_sign.texture = texture_id

    # Draw FINISH text on the red sign
    glPushAttrib(
        GL_ENABLE_BIT |
        GL_TEXTURE_BIT |
        GL_COLOR_BUFFER_BIT |
        GL_CURRENT_BIT
    )

    glEnable(GL_TEXTURE_2D)
    glEnable(GL_BLEND)

    glDisable(GL_DEPTH_TEST)
    
    glBlendFunc(
        GL_SRC_ALPHA,
        GL_ONE_MINUS_SRC_ALPHA
    )

    glColor3f(1, 1, 1)

    glBindTexture(GL_TEXTURE_2D, texture_id)

    glBegin(GL_QUADS)

    glTexCoord2f(0, 0)
    glVertex3f(-3.5, 4.73, finish_z + 0.35)

    glTexCoord2f(1, 0)
    glVertex3f(3.5, 4.73, finish_z + 0.35)

    glTexCoord2f(1, 1)
    glVertex3f(3.5, 5.37, finish_z + 0.35)

    glTexCoord2f(0, 1)
    glVertex3f(-3.5, 5.37, finish_z + 0.35)

    glEnd()

    glBindTexture(GL_TEXTURE_2D, 0)

    glPopAttrib()

def create_ground_texture():

    texture_surface = pygame.Surface((128, 128))

    for y in range(128):
        for x in range(128):

            green = random.randint(65, 110)
            red = random.randint(20, 40)
            blue = random.randint(15, 30)

            # Small variations in grass
            if random.random() < 0.12:
                green = random.randint(35, 60)

            texture_surface.set_at(
                (x, y),
                (red, green, blue)
            )

    texture_data = pygame.image.tostring(
        texture_surface,
        "RGB",
        True
    )

    texture_id = glGenTextures(1)

    glBindTexture(GL_TEXTURE_2D, texture_id)

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_MIN_FILTER,
        GL_LINEAR
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_MAG_FILTER,
        GL_LINEAR
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_WRAP_S,
        GL_REPEAT
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_WRAP_T,
        GL_REPEAT
    )

    glTexImage2D(
        GL_TEXTURE_2D,
        0,
        GL_RGB,
        128,
        128,
        0,
        GL_RGB,
        GL_UNSIGNED_BYTE,
        texture_data
    )

    glBindTexture(GL_TEXTURE_2D, 0)

    return texture_id

def draw_ground(ground_texture):

    glPushAttrib(
        GL_ENABLE_BIT |
        GL_TEXTURE_BIT |
        GL_CURRENT_BIT
    )

    glEnable(GL_TEXTURE_2D)

    glBindTexture(GL_TEXTURE_2D, ground_texture)

    glColor3f(1.0, 1.0, 1.0)

    glBegin(GL_QUADS)

    glTexCoord2f(0, 0)
    glVertex3f(-100, -0.1, 20)

    glTexCoord2f(20, 0)
    glVertex3f(100, -0.1, 20)

    glTexCoord2f(20, 12)
    glVertex3f(100, -0.1, -100)

    glTexCoord2f(0, 12)
    glVertex3f(-100, -0.1, -100)

    glEnd()

    glBindTexture(GL_TEXTURE_2D, 0)

    glPopAttrib()



def draw_tree(x, z):

    glPushMatrix()
    glTranslatef(x, 0, z)

    quad = gluNewQuadric()

    # Tree trunk
    glColor3f(0.20, 0.075, 0.025)

    glPushMatrix()
    glRotatef(-90, 1, 0, 0)
    gluCylinder(quad, 0.28, 0.12, 3.2, 16, 6)
    glPopMatrix()

    # Main branches
    branches = [
        (-0.55, 1.5, -0.1, -35),
        (0.55, 1.7, 0.1, 35),
        (-0.4, 2.1, 0.0, -25),
        (0.4, 2.3, 0.0, 25),
        (0.0, 2.5, 0.0, 10)
    ]

    for bx, by, bz, angle in branches:

        glPushMatrix()

        glTranslatef(bx, by, bz)
        glRotatef(angle, 0, 0, 1)
        glRotatef(-90, 1, 0, 0)

        glColor3f(0.25, 0.09, 0.03)

        gluCylinder(quad, 0.13, 0.045, 1.0, 10, 4)

        glPopMatrix()

    # Main foliage clusters
    leaves = [
        (0.0, 3.5, 0.0, 0.85, 1.0, 0.85),
        (-0.75, 3.0, 0.0, 0.75, 0.85, 0.8),
        (0.75, 3.1, 0.0, 0.8, 0.9, 0.85),
        (-0.35, 4.0, 0.0, 0.7, 0.8, 0.7),
        (0.45, 4.1, 0.1, 0.75, 0.85, 0.7),
        (0.0, 2.9, 0.5, 0.7, 0.75, 0.7),
        (0.1, 3.3, -0.65, 0.75, 0.8, 0.7),
        (-1.0, 3.5, -0.2, 0.55, 0.65, 0.6),
        (1.0, 3.6, 0.2, 0.6, 0.7, 0.6),
        (-0.4, 3.2, 0.7, 0.55, 0.65, 0.55),
        (0.5, 3.4, -0.8, 0.6, 0.7, 0.55)
    ]

    colors = [
        (0.015, 0.20, 0.025),
        (0.025, 0.28, 0.035),
        (0.035, 0.34, 0.045),
        (0.045, 0.40, 0.055),
        (0.07, 0.45, 0.075)
    ]

    for i, leaf in enumerate(leaves):

        lx, ly, lz, sx, sy, sz = leaf

        glColor3f(*colors[i % len(colors)])

        glPushMatrix()

        glTranslatef(lx, ly, lz)
        glScalef(sx, sy, sz)

        gluSphere(quad, 1.0, 20, 16)

        glPopMatrix()

    # Small foliage details
    small_leaves = [
        (-0.8, 3.9, 0.2),
        (0.8, 3.8, -0.2),
        (0.0, 4.5, 0.0),
        (-0.5, 2.9, -0.3),
        (0.5, 3.0, 0.4)
    ]

    for lx, ly, lz in small_leaves:

        glColor3f(0.07, 0.43, 0.06)

        glPushMatrix()

        glTranslatef(lx, ly, lz)
        glScalef(0.35, 0.35, 0.35)

        gluSphere(quad, 1.0, 12, 10)

        glPopMatrix()

    glPopMatrix()




def draw_environment():

    # Trees on both sides of the road
    for z in range(15, -100, -12):

        draw_tree(-8, z)
        draw_tree(8, z)

def draw_barrier_block(x, z, color):

    glColor3f(*color)

    glBegin(GL_QUADS)

    # Front face
    glVertex3f(x - 0.25, 0.1, z)
    glVertex3f(x + 0.25, 0.1, z)
    glVertex3f(x + 0.25, 0.9, z)
    glVertex3f(x - 0.25, 0.9, z)

    # Back face
    glVertex3f(x - 0.25, 0.1, z - 1)
    glVertex3f(x + 0.25, 0.1, z - 1)
    glVertex3f(x + 0.25, 0.9, z - 1)
    glVertex3f(x - 0.25, 0.9, z - 1)

    # Left face
    glVertex3f(x - 0.25, 0.1, z)
    glVertex3f(x - 0.25, 0.1, z - 1)
    glVertex3f(x - 0.25, 0.9, z - 1)
    glVertex3f(x - 0.25, 0.9, z)

    # Right face
    glVertex3f(x + 0.25, 0.1, z)
    glVertex3f(x + 0.25, 0.1, z - 1)
    glVertex3f(x + 0.25, 0.9, z - 1)
    glVertex3f(x + 0.25, 0.9, z)

    # Top face
    glVertex3f(x - 0.25, 0.9, z)
    glVertex3f(x + 0.25, 0.9, z)
    glVertex3f(x + 0.25, 0.9, z - 1)
    glVertex3f(x - 0.25, 0.9, z - 1)

    glEnd()


def draw_barriers():

    # Concrete bases
    glColor3f(0.24, 0.25, 0.27)

    glBegin(GL_QUADS)

    # Left concrete base
    glVertex3f(-6.15, 0.12, 15)
    glVertex3f(-5.45, 0.12, 15)
    glVertex3f(-5.45, 0.12, -100)
    glVertex3f(-6.15, 0.12, -100)

    # Right concrete base
    glVertex3f(5.45, 0.12, 15)
    glVertex3f(6.15, 0.12, 15)
    glVertex3f(6.15, 0.12, -100)
    glVertex3f(5.45, 0.12, -100)

    glEnd()

    # Red and white safety blocks
    for z in range(15, -100, -1):

        if z % 2 == 0:
            color = (0.85, 0.035, 0.025)
        else:
            color = (0.92, 0.92, 0.92)

        draw_barrier_block(-5.8, z, color)
        draw_barrier_block(5.8, z, color)

    # Metal vertical supports
    glColor3f(0.28, 0.30, 0.33)

    for z in range(15, -100, -5):

        glBegin(GL_QUADS)

        # Left support
        glVertex3f(-5.52, 0.9, z)
        glVertex3f(-5.42, 0.9, z)
        glVertex3f(-5.42, 1.55, z)
        glVertex3f(-5.52, 1.55, z)

        glVertex3f(-5.52, 0.9, z - 0.18)
        glVertex3f(-5.42, 0.9, z - 0.18)
        glVertex3f(-5.42, 1.55, z - 0.18)
        glVertex3f(-5.52, 1.55, z - 0.18)

        # Right support
        glVertex3f(5.42, 0.9, z)
        glVertex3f(5.52, 0.9, z)
        glVertex3f(5.52, 1.55, z)
        glVertex3f(5.42, 1.55, z)

        glVertex3f(5.42, 0.9, z - 0.18)
        glVertex3f(5.52, 0.9, z - 0.18)
        glVertex3f(5.52, 1.55, z - 0.18)
        glVertex3f(5.42, 1.55, z - 0.18)

        glEnd()

    # Continuous metallic guardrails
    glColor3f(0.48, 0.51, 0.55)

    glBegin(GL_QUADS)

    # Left upper rail
    glVertex3f(-5.55, 1.35, 15)
    glVertex3f(-5.38, 1.35, 15)
    glVertex3f(-5.38, 1.55, -100)
    glVertex3f(-5.55, 1.55, -100)

    # Left lower rail
    glVertex3f(-5.55, 1.05, 15)
    glVertex3f(-5.38, 1.05, 15)
    glVertex3f(-5.38, 1.20, -100)
    glVertex3f(-5.55, 1.20, -100)

    # Right upper rail
    glVertex3f(5.38, 1.35, 15)
    glVertex3f(5.55, 1.35, 15)
    glVertex3f(5.55, 1.55, -100)
    glVertex3f(5.38, 1.55, -100)

    # Right lower rail
    glVertex3f(5.38, 1.05, 15)
    glVertex3f(5.55, 1.05, 15)
    glVertex3f(5.55, 1.20, -100)
    glVertex3f(5.38, 1.20, -100)

    glEnd()

    # Reflective safety strips
    glColor3f(1.0, 0.78, 0.12)

    glBegin(GL_QUADS)

    for z in range(14, -100, -5):

        # Left reflectors
        glVertex3f(-5.37, 1.58, z)
        glVertex3f(-5.35, 1.58, z)
        glVertex3f(-5.35, 1.72, z - 0.7)
        glVertex3f(-5.37, 1.72, z - 0.7)

        # Right reflectors
        glVertex3f(5.35, 1.58, z)
        glVertex3f(5.37, 1.58, z)
        glVertex3f(5.37, 1.72, z - 0.7)
        glVertex3f(5.35, 1.72, z - 0.7)

    glEnd()

def draw_street_light(x, z):

    glPushMatrix()

    glTranslatef(x, 0, z)

    # Metal pole
    glColor3f(0.18, 0.18, 0.20)

    glPushMatrix()
    glRotatef(-90, 1, 0, 0)

    quad = gluNewQuadric()
    gluCylinder(quad, 0.09, 0.07, 5.5, 12, 4)

    glPopMatrix()

    # Horizontal arm
    glPushMatrix()

    glTranslatef(0, 5.5, 0)
    glRotatef(90, 0, 1, 0)

    gluCylinder(quad, 0.07, 0.05, 1.2, 12, 4)

    glPopMatrix()

    # Lamp
    glPushMatrix()

    glTranslatef(1.2, 5.5, 0)

    glColor3f(1.0, 0.95, 0.65)


    glBegin(GL_QUADS)

    glVertex3f(-0.25, 0, -0.2)
    glVertex3f(0.25, 0, -0.2)
    glVertex3f(0.25, 0, 0.2)
    glVertex3f(-0.25, 0, 0.2)

    glEnd()


    glPopMatrix()

    glPopMatrix()


def draw_street_lights():

    for z in range(12, -100, -20):

        draw_street_light(-7, z)
        draw_street_light(7, z)


def draw_nitro_effect(nitro_speed, road_offset):

    if nitro_speed <= 1:
        return

    intensity = min(1.0, nitro_speed / 80.0)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    # Main speed streaks
    glLineWidth(2.5)

    glBegin(GL_LINES)

    for i in range(18):

        z = 10 - i * 6 - road_offset

        alpha = 0.15 + intensity * 0.65

        # Cyan color
        glColor4f(0.0, 0.7, 1.0, alpha)

        # Left outer streak
        glVertex3f(-6.2, 0.5, z)
        glVertex3f(-7.0, 1.8, z - 3)

        # Right outer streak
        glVertex3f(6.2, 0.5, z)
        glVertex3f(7.0, 1.8, z - 3)

        # Inner left streak
        glVertex3f(-5.0, 0.4, z - 2)
        glVertex3f(-5.8, 1.5, z - 5)

        # Inner right streak
        glVertex3f(5.0, 0.4, z - 2)
        glVertex3f(5.8, 1.5, z - 5)

    glEnd()

    # Bright central streaks
    glLineWidth(4.0)

    glBegin(GL_LINES)

    for i in range(8):

        z = 5 - i * 12 - road_offset

        glColor4f(0.2, 0.85, 1.0, intensity * 0.8)

        glVertex3f(-7.2, 0.7, z)
        glVertex3f(-7.8, 2.0, z - 4)

        glVertex3f(7.2, 0.7, z)
        glVertex3f(7.8, 2.0, z - 4)

    glEnd()

    glLineWidth(1.0)

    glDisable(GL_BLEND)
def draw_nitro_glow(nitro_speed, player_x):

    if nitro_speed <= 1:
        return

    intensity = min(1.0, nitro_speed / 80.0)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE)

    glDisable(GL_DEPTH_TEST)

    glPushMatrix()

    glTranslatef(player_x, 0.15, 3.0)

    glBegin(GL_TRIANGLE_FAN)

    glColor4f(0.0, 0.6, 1.0, intensity * 0.4)

    glVertex3f(0.0, 0.02, 0.0)

    for i in range(65):

        angle = 2.0 * 3.14159 * i / 64

        x = 0.9 * __import__("math").cos(angle)
        z = 3.5 * __import__("math").sin(angle)

        glColor4f(0.0, 0.6, 1.0, 0.0)

        glVertex3f(x, 0.02, z)

    glEnd()

    glPopMatrix()

    glEnable(GL_DEPTH_TEST)
    glDisable(GL_BLEND)

def draw_speedometer(effective_speed, distance, current_lap, race_time,
                     nitro_timer, nitro_cooldown):

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    hud_offset = HEIGHT - 230
    glTranslatef(0, hud_offset, 0)

    glDisable(GL_DEPTH_TEST)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    # Background panel
    glColor3f(0.05, 0.05, 0.05)

    glBegin(GL_QUADS)
    glVertex2f(30, 30)
    glVertex2f(550, 30)
    glVertex2f(550, 200)
    glVertex2f(30, 200)
    glEnd()

    font = pygame.font.SysFont("Arial", 30, bold=True)
    small_font = pygame.font.SysFont("Arial", 22, bold=True)

    # Speed
    speed_text = font.render(
        f"{int(effective_speed):03d}", True, (255, 255, 255)
    )

    label_text = font.render(
        "KM/H", True, (0, 200, 255)
    )

    glWindowPos2f(50, 155 + hud_offset)
    glDrawPixels(
        speed_text.get_width(), speed_text.get_height(),
        GL_RGBA, GL_UNSIGNED_BYTE,
        pygame.image.tostring(speed_text, "RGBA", True)
    )

    glWindowPos2f(145, 155 + hud_offset)
    glDrawPixels(
        label_text.get_width(), label_text.get_height(),
        GL_RGBA, GL_UNSIGNED_BYTE,
        pygame.image.tostring(label_text, "RGBA", True)
    )

    # Speed bar
    glColor3f(0.3, 0.3, 0.3)

    glBegin(GL_QUADS)
    glVertex2f(50, 125)
    glVertex2f(320, 125)
    glVertex2f(320, 140)
    glVertex2f(50, 140)
    glEnd()

    bar_width = (max(0, min(effective_speed, 280)) / 280.0) * 270

    glColor3f(0.0, 0.7, 1.0)

    glBegin(GL_QUADS)
    glVertex2f(50, 125)
    glVertex2f(50 + bar_width, 125)
    glVertex2f(50 + bar_width, 140)
    glVertex2f(50, 140)
    glEnd()

    # Distance
    distance_text = small_font.render(
        f"DISTANCE: {int(distance)} M",
        True, (255, 255, 255)
    )

    glWindowPos2f(50, 95 + hud_offset)
    glDrawPixels(
        distance_text.get_width(), distance_text.get_height(),
        GL_RGBA, GL_UNSIGNED_BYTE,
        pygame.image.tostring(distance_text, "RGBA", True)
    )

    # Lap
    lap_text = small_font.render(
        f"LAP: {current_lap}/3",
        True, (255, 220, 0)
    )

    glWindowPos2f(50, 60 + hud_offset)
    glDrawPixels(
        lap_text.get_width(), lap_text.get_height(),
        GL_RGBA, GL_UNSIGNED_BYTE,
        pygame.image.tostring(lap_text, "RGBA", True)
    )

    # Time
    time_text = small_font.render(
        f"TIME: {race_time:.1f} S",
        True, (255, 255, 255)
    )

    glWindowPos2f(190, 60 + hud_offset)
    glDrawPixels(
        time_text.get_width(), time_text.get_height(),
        GL_RGBA, GL_UNSIGNED_BYTE,
        pygame.image.tostring(time_text, "RGBA", True)
    )

    # Nitro status
    if nitro_timer > 0:
        nitro_status = "BOOST ACTIVE"
        nitro_color = (0, 200, 255)

    elif nitro_cooldown > 0:
        nitro_status = "RECHARGING"
        nitro_color = (255, 180, 0)

    else:
        nitro_status = "NITRO READY"
        nitro_color = (0, 255, 100)

    nitro_text = small_font.render(
        nitro_status, True, nitro_color
    )

    glWindowPos2f(370, 155 + hud_offset)
    glDrawPixels(
        nitro_text.get_width(), nitro_text.get_height(),
        GL_RGBA, GL_UNSIGNED_BYTE,
        pygame.image.tostring(nitro_text, "RGBA", True)
    )

    # Nitro bar background
    glColor3f(0.3, 0.3, 0.3)

    glBegin(GL_QUADS)
    glVertex2f(370, 125)
    glVertex2f(520, 125)
    glVertex2f(520, 140)
    glVertex2f(370, 140)
    glEnd()

    # Nitro recharge progress
    nitro_progress = max(
        0.0,
        min(1.0, (6.0 - nitro_cooldown) / 6.0)
    )

    glColor3f(*nitro_color)

    glBegin(GL_QUADS)
    glVertex2f(370, 125)
    glVertex2f(370 + nitro_progress * 150, 125)
    glVertex2f(370 + nitro_progress * 150, 140)
    glVertex2f(370, 140)
    glEnd()

    # Restore OpenGL states
    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()

    glMatrixMode(GL_MODELVIEW)



def draw_finish_screen(race_time, player_position):

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()

    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_DEPTH_TEST)

    # Dark background
    glColor3f(0.02, 0.02, 0.02)

    glBegin(GL_QUADS)
    glVertex2f(0, 0)
    glVertex2f(WIDTH, 0)
    glVertex2f(WIDTH, HEIGHT)
    glVertex2f(0, HEIGHT)
    glEnd()

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    font = pygame.font.SysFont("Arial", 55, bold=True)
    small_font = pygame.font.SysFont("Arial", 30, bold=True)

    # Race title
    title = font.render(
        "RACE FINISHED!",
        True,
        (0, 200, 255)
    )

    # Final position
    positions = {
        1: "1ST PLACE - RACE WINNER!",
        2: "2ND PLACE",
        3: "3RD PLACE",
        4: "4TH PLACE",
        5: "5TH PLACE",
        6: "6TH PLACE"
    }

    place_message = positions.get(
        player_position,
        "RACE COMPLETED"
    )

    place_color = (
        (255, 215, 0) if player_position == 1
        else (0, 200, 255)
    )

    place_text = small_font.render(
        place_message,
        True,
        place_color
    )

    # Final time
    result = small_font.render(
        f"Your Time: {race_time:.2f} Seconds",
        True,
        (255, 255, 255)
    )

    # Restart instructions
    message = small_font.render(
        "Press R to Restart | ESC to Exit",
        True,
        (255, 220, 0)
    )

    # Draw title
    glWindowPos2f(
        WIDTH // 2 - title.get_width() // 2,
        480
    )

    glDrawPixels(
        title.get_width(),
        title.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(title, "RGBA", True)
    )

    # Draw final position
    glWindowPos2f(
        WIDTH // 2 - place_text.get_width() // 2,
        380
    )

    glDrawPixels(
        place_text.get_width(),
        place_text.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(place_text, "RGBA", True)
    )

    # Draw time
    glWindowPos2f(
        WIDTH // 2 - result.get_width() // 2,
        310
    )

    glDrawPixels(
        result.get_width(),
        result.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(result, "RGBA", True)
    )

    # Draw instructions
    glWindowPos2f(
        WIDTH // 2 - message.get_width() // 2,
        220
    )

    glDrawPixels(
        message.get_width(),
        message.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(message, "RGBA", True)
    )

    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()

    glMatrixMode(GL_MODELVIEW)


def draw_pause_screen():

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()

    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_DEPTH_TEST)

    # Dark background
    glColor3f(0.02, 0.02, 0.02)

    glBegin(GL_QUADS)
    glVertex2f(0, 0)
    glVertex2f(WIDTH, 0)
    glVertex2f(WIDTH, HEIGHT)
    glVertex2f(0, HEIGHT)
    glEnd()

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    font = pygame.font.SysFont("Arial", 60, bold=True)
    small_font = pygame.font.SysFont("Arial", 30, bold=True)

    title = font.render(
        "PAUSED",
        True,
        (0, 200, 255)
    )

    message = small_font.render(
        "Press P to Continue",
        True,
        (255, 255, 255)
    )

    glWindowPos2f(
        WIDTH // 2 - title.get_width() // 2,
        430
    )

    glDrawPixels(
        title.get_width(),
        title.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(title, "RGBA", True)
    )

    glWindowPos2f(
        WIDTH // 2 - message.get_width() // 2,
        330
    )

    glDrawPixels(
        message.get_width(),
        message.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(message, "RGBA", True)
    )

    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()

    glMatrixMode(GL_MODELVIEW)
def draw_start_screen():

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()

    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_DEPTH_TEST)

    # Background
    glColor3f(0.02, 0.03, 0.08)

    glBegin(GL_QUADS)
    glVertex2f(0, 0)
    glVertex2f(WIDTH, 0)
    glVertex2f(WIDTH, HEIGHT)
    glVertex2f(0, HEIGHT)
    glEnd()

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    font = pygame.font.SysFont("Arial", 65, bold=True)
    medium_font = pygame.font.SysFont("Arial", 32, bold=True)
    small_font = pygame.font.SysFont("Arial", 22)

    # Game title
    title = font.render(
        "3D RACING CHALLENGE",
        True,
        (0, 200, 255)
    )

    glWindowPos2f(
        WIDTH // 2 - title.get_width() // 2,
        520
    )

    glDrawPixels(
        title.get_width(),
        title.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(title, "RGBA", True)
    )

    # Start button
    button = medium_font.render(
        "PRESS ENTER TO START",
        True,
        (0, 255, 100)
    )

    glWindowPos2f(
        WIDTH // 2 - button.get_width() // 2,
        350
    )

    glDrawPixels(
        button.get_width(),
        button.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(button, "RGBA", True)
    )

    # Controls
    controls = [
        "UP / DOWN  - Accelerate / Brake",
        "LEFT / RIGHT - Change Lane",
        "SPACE - Nitro Boost",
        "P - Pause"
    ]

    y = 270

    for line in controls:

        text_surface = small_font.render(
            line,
            True,
            (220, 220, 220)
        )

        glWindowPos2f(
            WIDTH // 2 - text_surface.get_width() // 2,
            y
        )

        glDrawPixels(
            text_surface.get_width(),
            text_surface.get_height(),
            GL_RGBA,
            GL_UNSIGNED_BYTE,
            pygame.image.tostring(text_surface, "RGBA", True)
        )

        y -= 35

    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()

    glMatrixMode(GL_MODELVIEW)
def reset_race():

    global player_speed
    global effective_speed
    global distance_m
    global current_lap
    global race_time
    global race_finished
    global nitro_timer
    global nitro_cooldown
    global nitro_speed
    global nitro_was_active
    global collision_cooldown
    global slow_timer
    global camera_shake
    global road_offset
    global player_x
    global current_lane
    global enemies
    global paused
    global started

    player_speed = 100.0
    effective_speed = 100.0

    distance_m = 0.0
    current_lap = 1
    race_time = 0.0
    race_finished = False

    nitro_timer = 0.0
    nitro_cooldown = 0.0
    nitro_speed = 0.0
    nitro_was_active = False

    collision_cooldown = 0.0
    slow_timer = 0.0
    camera_shake = 0.0

    road_offset = 0.0

    current_lane = 1
    player_x = 0.0

    enemies = [
        {"x": -3.3, "z": -30.0},
        {"x": 0.0, "z": -55.0},
        {"x": 3.3, "z": -80.0},
        {"x": -3.3, "z": -105.0},
        {"x": 3.3, "z": -130.0}
    ]

    paused = False
    started = True


def draw_race_position(player_position):

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_DEPTH_TEST)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    # Background panel
    glColor3f(0.05, 0.05, 0.05)

    glBegin(GL_QUADS)
    glVertex2f(WIDTH - 250, HEIGHT - 100)
    glVertex2f(WIDTH - 20, HEIGHT - 100)
    glVertex2f(WIDTH - 20, HEIGHT - 25)
    glVertex2f(WIDTH - 250, HEIGHT - 25)
    glEnd()

    # Position text
    font = pygame.font.SysFont("Arial", 30, bold=True)

    position_text = font.render(
        f"POSITION: {player_position}/6",
        True,
        (0, 200, 255)
    )

    glWindowPos2f(WIDTH - 235, HEIGHT - 75)

    glDrawPixels(
        position_text.get_width(),
        position_text.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(position_text, "RGBA", True)
    )

    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()

    glMatrixMode(GL_MODELVIEW)


def draw_countdown_screen(countdown_timer):

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_DEPTH_TEST)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    # Countdown text
    font = pygame.font.SysFont("Arial", 100, bold=True)

    if countdown_timer > 3:
        countdown_text = "3"
        color = (255, 255, 255)

    elif countdown_timer > 2:
        countdown_text = "2"
        color = (255, 220, 0)

    elif countdown_timer > 1:
        countdown_text = "1"
        color = (255, 100, 0)

    else:
        countdown_text = "GO!"
        color = (0, 255, 100)

    text_surface = font.render(
        countdown_text,
        True,
        color
    )

    glWindowPos2f(
        WIDTH // 2 - text_surface.get_width() // 2,
        HEIGHT // 2 - text_surface.get_height() // 2
    )

    glDrawPixels(
        text_surface.get_width(),
        text_surface.get_height(),
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(text_surface, "RGBA", True)
    )

    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()

    glMatrixMode(GL_MODELVIEW)



def main():

    pygame.init()
    # Initialize Nitro Sounds
    pygame.mixer.init()

    nitro_start_sound = pygame.mixer.Sound("sounds/Boost-start.ogg")
    nitro_loop_sound = pygame.mixer.Sound("sounds/Boost-loop.ogg")
    nitro_end_sound = pygame.mixer.Sound("sounds/Boost-end.ogg")

    # Separate audio channels
    nitro_channel = pygame.mixer.Channel(1)
    nitro_loop_channel = pygame.mixer.Channel(2)
    pygame.display.set_mode(
        (WIDTH, HEIGHT),
        DOUBLEBUF | OPENGL
    )

    pygame.display.set_caption("3D Racing Challenge")

    glEnable(GL_DEPTH_TEST)
    road_texture = create_road_texture()
    ground_texture = create_ground_texture()
    # Sky color
    glClearColor(0.4, 0.7, 1.0, 1)

    # Atmospheric fog
    glEnable(GL_FOG)

    glFogi(GL_FOG_MODE, GL_LINEAR)

    glFogfv(
      GL_FOG_COLOR,
      (0.4, 0.7, 1.0, 1.0)
    )

    glFogf(GL_FOG_START, 45.0)
    glFogf(GL_FOG_END, 150.0)
    glHint(GL_FOG_HINT, GL_NICEST)

    # Load Porsche model
    car = CarModel("models/free_1975_porsche_911_930_turbo.glb")

    clock = pygame.time.Clock()

    # Player movement
    lane_positions = [-3.3, 0, 3.3]
    current_lane = 1
    player_x = 0.0

    # AI Racing Opponents
    enemies = [
     {"x": -3.3, "distance": 35.0, "speed": 105.0, "hit": False,
     "target_lane": -3.3, "lane_timer": 2.0},

     {"x": 0.0, "distance": 65.0, "speed": 115.0, "hit": False,
     "target_lane": 0.0, "lane_timer": 3.0},

     {"x": 3.3, "distance": 95.0, "speed": 125.0, "hit": False,
     "target_lane": 3.3, "lane_timer": 4.0},

     {"x": -3.3, "distance": 125.0, "speed": 95.0, "hit": False,
     "target_lane": -3.3, "lane_timer": 5.0},

     {"x": 3.3, "distance": 155.0, "speed": 135.0, "hit": False,
     "target_lane": 3.3, "lane_timer": 3.5}
    ]
    # Nitro system
    nitro_timer = 0.0
    nitro_cooldown = 0.0
    nitro_duration = 2.5
    nitro_power = 80.0
    nitro_cooldown_time = 6.0
    nitro_speed = 0.0
    nitro_acceleration = 160.0
    nitro_was_active = False
    nitro_sound_active = False

    
    # Player speed system
    normal_player_speed = 100.0
    player_speed = normal_player_speed
    effective_speed = player_speed
    distance_m = 0.0
    max_player_speed = 240.0
    min_player_speed = 0.0
    
    # Race system
    total_laps = 3
    current_lap = 1

    lap_distance = 500.0
    race_finished = False

    race_time = 0.0

    acceleration = 60.0
    braking = 120.0

    collision_cooldown = 0.0
    slow_timer = 0.0

    # Camera shake system
    camera_shake = 0.0
    camera_shake_duration = 0.3

    # Road movement
    road_offset = 0.0
    paused = False
    running = True
    reset_race = False
    started = False
    countdown_active = False
    countdown_timer = 0.0
    race_start_effect = 0.0
    while running:

        delta_time = clock.tick(30) / 1000.0
        # Race start effect timer
        if race_start_effect > 0:

         race_start_effect = max(
         0.0,
         race_start_effect - delta_time
        )

        # Events
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r and race_finished:
                    reset_race = True   
                elif event.key == pygame.K_RETURN and not started:
                    started = True
                    countdown_active = True
                    countdown_timer = 4.0
                elif event.key == pygame.K_p:
                    paused = not paused
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    current_lane = max(0, current_lane - 1)

                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    current_lane = min(2, current_lane + 1)
                
        
                # Restart race
        if reset_race:

            player_speed = normal_player_speed
            effective_speed = normal_player_speed

            distance_m = 0.0
            current_lap = 1
            race_time = 0.0
            race_finished = False

            nitro_timer = 0.0
            nitro_cooldown = 0.0
            nitro_speed = 0.0
            nitro_was_active = False

            collision_cooldown = 0.0
            slow_timer = 0.0
            camera_shake = 0.0

            road_offset = 0.0

            current_lane = 1
            player_x = 0.0

            # AI Racing Opponents
            enemies = [
              {"x": -3.3, "distance": 35.0, "speed": 105.0, "hit": False,
               "target_lane": -3.3, "lane_timer": 2.0},

              {"x": 0.0, "distance": 65.0, "speed": 115.0, "hit": False,
               "target_lane": 0.0, "lane_timer": 3.0},

              {"x": 3.3, "distance": 95.0, "speed": 125.0, "hit": False,
               "target_lane": 3.3, "lane_timer": 4.0},

              {"x": -3.3, "distance": 125.0, "speed": 95.0, "hit": False,
               "target_lane": -3.3, "lane_timer": 5.0},

              {"x": 3.3, "distance": 155.0, "speed": 135.0, "hit": False,
               "target_lane": 3.3, "lane_timer": 3.5}
            ]

            paused = False

            started = True
            countdown_active = True
            countdown_timer = 4.0

            race_start_effect = 0.0

            reset_race = False
        # Start Menu
        if not started:

            glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

            draw_start_screen()

            pygame.display.flip()

            continue
        
        # Race Countdown
        if countdown_active:

            countdown_timer -= delta_time

            if countdown_timer <= 0:

                countdown_active = False
                race_start_effect = 0.5
                camera_shake = camera_shake_duration

            else:

                glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

                draw_countdown_screen(countdown_timer)

                pygame.display.flip()

                continue

        # Finish screen
        if race_finished:

            glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
            draw_finish_screen(race_time, player_position)
            pygame.display.flip()
            continue

        # Pause screen
        if paused:

            glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
            draw_pause_screen()
            pygame.display.flip()
            continue

        # Get keyboard input
        keys = pygame.key.get_pressed()
        

        # Acceleration and braking
        if keys[pygame.K_UP]:

            player_speed += acceleration * delta_time

        elif keys[pygame.K_DOWN]:

            player_speed -= braking * delta_time

        else:

            if player_speed < normal_player_speed:

                player_speed = min(
                    normal_player_speed,
                    player_speed + acceleration * delta_time
                )

            elif player_speed > normal_player_speed:

                player_speed = max(
                    normal_player_speed,
                    player_speed - acceleration * delta_time
                )

        player_speed = max(
            min_player_speed,
            min(player_speed, max_player_speed)
        )

        # Nitro cooldown
        if nitro_cooldown > 0:

            nitro_cooldown = max(
                0.0,
                nitro_cooldown - delta_time
            )

        
        # Nitro System
        if keys[pygame.K_SPACE] and nitro_cooldown <= 0:

            nitro_timer = 1.0

            nitro_speed = min(
                nitro_power,
                nitro_speed + nitro_acceleration * delta_time
            )

            nitro_was_active = True

            # Play Nitro Start Sound
            if not nitro_sound_active:
                nitro_channel.play(nitro_start_sound)
                nitro_sound_active = True

            # Play Nitro Loop after Start Sound
            if (not nitro_channel.get_busy()
                    and not nitro_loop_channel.get_busy()):
                nitro_loop_channel.play(nitro_loop_sound, loops=-1)

        else:

            nitro_timer = 0.0

            nitro_speed = max(
                0.0,
                nitro_speed - nitro_acceleration * delta_time
            )

            # Stop Nitro Sounds when Space is released
            if nitro_sound_active and not keys[pygame.K_SPACE]:

                nitro_loop_channel.stop()
                nitro_channel.play(nitro_end_sound)

                nitro_sound_active = False

            if nitro_was_active and not keys[pygame.K_SPACE]:

                nitro_cooldown = nitro_cooldown_time
                nitro_was_active = False


        # Calculate effective speed
        effective_speed = min(
            player_speed + nitro_speed,
            280.0
        )

        # Calculate travelled distance in meters
        distance_m += (effective_speed / 3.6) * delta_time

                # Update race progress
        finish_distance = total_laps * lap_distance + 1.5

        if not race_finished:

         race_time += delta_time

         if distance_m >= finish_distance:

             distance_m = finish_distance
             current_lap = total_laps
             race_finished = True

         else:

             current_lap = int(distance_m // lap_distance) + 1

        if distance_m >= finish_distance:
          race_finished = True
        # Collision timers
        if collision_cooldown > 0:
            collision_cooldown -= delta_time

        if slow_timer > 0:
            slow_timer -= delta_time
            player_speed = min(player_speed, 50.0)

        # Move road
        road_offset += (effective_speed / 3.6) * delta_time

        if road_offset >= 8:
            road_offset -= 8

        # Smooth player movement
        target_x = lane_positions[current_lane]

        player_x += (
            (target_x - player_x)
            * min(1, delta_time * 8)
        )

               

       
        
        # Update AI Racing Opponents

        for enemy in enemies:

            # Dynamic AI Speed
            ai_speed = enemy["speed"]

            # Calculate distance gap from player
            distance_gap = distance_m - enemy["distance"]

            # Increase speed when AI is far behind
            if distance_gap > 40:
                ai_speed += 15

            # Reduce speed when AI is far ahead
            elif distance_gap < -40:
                ai_speed -= 10

            # Limit AI speed
            ai_speed = max(80, min(ai_speed, 160))

            # Update opponent distance
            enemy["distance"] += (ai_speed / 3.6) * delta_time

            # AI lane changing timer
            enemy["lane_timer"] -= delta_time

            # Detect slower cars ahead
            car_ahead = False

            for other in enemies:

                if other is enemy:
                    continue

                same_lane = abs(enemy["x"] - other["x"]) < 1.5

                other_ahead = (
                    other["distance"] > enemy["distance"]
                    and other["distance"] - enemy["distance"] < 20
                    and other["speed"] < ai_speed
                )

                if same_lane and other_ahead:
                    car_ahead = True
                    break

            # Decide when to change lane
            if enemy["lane_timer"] <= 0 or car_ahead:

                current_index = min(
                    range(len(lane_positions)),
                    key=lambda i: abs(lane_positions[i] - enemy["x"])
                )

                possible_lanes = []

                if current_index > 0:
                    possible_lanes.append(lane_positions[current_index - 1])

                if current_index < 2:
                    possible_lanes.append(lane_positions[current_index + 1])

                safe_lanes = []

                for lane in possible_lanes:

                    lane_busy = any(
                        abs(lane - other["x"]) < 1.5
                        and abs(enemy["distance"] - other["distance"]) < 15
                        for other in enemies
                        if other is not enemy
                    )

                    if not lane_busy:
                        safe_lanes.append(lane)

                if safe_lanes:
                    enemy["target_lane"] = random.choice(safe_lanes)

                enemy["lane_timer"] = random.uniform(2.0, 5.0)

            # Avoid other AI cars
            for other in enemies:

                if other is enemy:
                    continue

                same_lane = abs(enemy["target_lane"] - other["x"]) < 1.5
                close_distance = abs(enemy["distance"] - other["distance"]) < 12.0

                if same_lane and close_distance:

                    available_lanes = []

                    for lane in lane_positions:

                        lane_busy = any(
                            abs(lane - other_car["x"]) < 1.5
                            and abs(enemy["distance"] - other_car["distance"]) < 12.0
                            for other_car in enemies
                            if other_car is not enemy
                        )

                        if not lane_busy:
                            available_lanes.append(lane)

                    if available_lanes:
                        enemy["target_lane"] = random.choice(available_lanes)

            # Smooth lane movement
            enemy["x"] += (
                (enemy["target_lane"] - enemy["x"])
                * min(1, delta_time * 2.5)
            )

            # Calculate opponent position relative to player
            enemy["z"] = 3 - (enemy["distance"] - distance_m)

                        # Collision Detection and Response

            collision_x = abs(player_x - enemy["x"]) < 1.5
            collision_z = abs(3 - enemy["z"]) < 2.5

            collision = collision_x and collision_z

            if collision and not enemy["hit"]:

                # Player slowdown
                slow_timer = 1.5

                # Camera shake
                camera_shake = camera_shake_duration

                # Push opponent away
                if enemy["distance"] > distance_m:
                    enemy["distance"] = distance_m + 3.0
                else:
                    enemy["distance"] = distance_m - 3.0

                # Push opponent sideways
                if enemy["x"] >= player_x:
                    enemy["target_lane"] = 3.3
                else:
                    enemy["target_lane"] = -3.3

                enemy["hit"] = True

            if not collision:
                enemy["hit"] = False

                # Calculate Race Position

        player_position = 1

        for enemy in enemies:

            if enemy["distance"] > distance_m:
                player_position += 1
        # Update camera shake
        shake_x = 0.0
        shake_y = 0.0

        if camera_shake > 0:

            camera_shake -= delta_time

            shake_x = random.uniform(-0.15, 0.15)
            shake_y = random.uniform(-0.08, 0.08)

        # Clear screen
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        draw_sky()
        setup_camera(shake_x, shake_y, player_x)

        # Draw environment
        draw_ground(ground_texture)
        draw_road(road_offset, road_texture)
        draw_finish_line(distance_m)
        draw_finish_sign(distance_m)
        draw_environment()
        draw_barriers()
        draw_street_lights()
        draw_nitro_effect(nitro_speed, road_offset)

        draw_nitro_glow(nitro_speed, player_x)
        # Draw player car
        glPushMatrix()

        glTranslatef(player_x, 0.48, 3)
        glRotatef(180, 0, 1, 0)

        car.draw(
     paint_color=(0.85, 0.025, 0.02, 1.0)
      )

        glPopMatrix()

        
        # Draw all enemy cars

        enemy_colors = [
            (0.05, 0.25, 0.9, 1.0),   # Blue
            (0.95, 0.75, 0.02, 1.0),  # Yellow
            (0.05, 0.65, 0.15, 1.0),  # Green
            (0.8, 0.8, 0.8, 1.0),     # Silver
            (0.55, 0.05, 0.7, 1.0)    # Purple
        ]

        for enemy_index, enemy in enumerate(enemies):

            glPushMatrix()

            glTranslatef(
                enemy["x"], 0.48, enemy["z"]
            )

            glRotatef(180, 0, 1, 0)

            car.draw(
                paint_color=enemy_colors[
                    enemy_index % len(enemy_colors)
                ]
            )

            glPopMatrix()

        # Draw race position
        draw_race_position(player_position)
        # Draw speedometer
        draw_speedometer(
            effective_speed,
            distance_m,
            current_lap,
            race_time,
            nitro_timer,
            nitro_cooldown
        )

        pygame.display.flip()


    pygame.quit()


if __name__ == "__main__":
    main()

