
import math
import random

from OpenGL.GL  import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

# Shared GLU quadric — created once and reused for all sphere / cylinder calls.
_quad = None

# Cached star positions so they are not re-computed every frame.
_star_cache: list = []


# Initialisation──────────────────────────────────────────────────────────

def init_quadric() -> None:
   
    global _quad
    _quad = gluNewQuadric()
    gluQuadricNormals(_quad, GLU_SMOOTH)
    gluQuadricDrawStyle(_quad, GLU_FILL)


def _build_star_cache(count: int = 600, seed: int = 42) -> None:
  
    global _star_cache
    rng = random.Random(seed)
    _star_cache = []
    r = 800
    for _ in range(count):
        phi   = rng.uniform(0, 2 * math.pi)
        theta = rng.uniform(0, math.pi)
        x = r * math.sin(theta) * math.cos(phi)
        y = r * math.sin(theta) * math.sin(phi)
        z = r * math.cos(theta)
        b = rng.uniform(0.5, 1.0)
        c = rng.uniform(0.8, 1.0)   # slight colour tint
        _star_cache.append((x, y, z, b, c))


# Primitive drawing───────────────────────────────────────────────────────

def draw_sphere(radius: float, slices: int = 32, stacks: int = 16,
                wireframe: bool = False) -> None:
 
    style = GLU_LINE if wireframe else GLU_FILL
    gluQuadricDrawStyle(_quad, style)
    gluSphere(_quad, radius, slices, stacks)


def draw_circle_xz(radius: float, segments: int = 128) -> None:
   
    glBegin(GL_LINE_LOOP)
    for i in range(segments):
        a = 2.0 * math.pi * i / segments
        glVertex3f(radius * math.cos(a), 0.0, radius * math.sin(a))
    glEnd()


def draw_ring(inner_r: float, outer_r: float,
              segments: int = 80, slices: int = 8) -> None:
   
    for j in range(slices):
        r0 = inner_r + (outer_r - inner_r) * j       / slices
        r1 = inner_r + (outer_r - inner_r) * (j + 1) / slices
        t  = j / slices                               # 0 → 1 across width
        alpha = 0.55 - 0.3 * abs(t - 0.5) * 2        # max opacity at centre

        glBegin(GL_QUAD_STRIP)
        for i in range(segments + 1):
            a  = 2.0 * math.pi * i / segments
            ca = math.cos(a)
            sa = math.sin(a)
            glColor4f(0.85, 0.78, 0.58, alpha)
            glVertex3f(r0 * ca, 0.0, r0 * sa)
            glVertex3f(r1 * ca, 0.0, r1 * sa)
        glEnd()


def draw_grid(size: int = 300, step: int = 30) -> None:
    
    glColor4f(0.20, 0.25, 0.35, 0.5)
    glBegin(GL_LINES)
    for x in range(-size, size + step, step):
        glVertex3f(x, 0, -size)
        glVertex3f(x, 0,  size)
    for z in range(-size, size + step, step):
        glVertex3f(-size, 0, z)
        glVertex3f( size, 0, z)
    glEnd()


def draw_stars(count: int = 600, seed: int = 42) -> None:
    
    if not _star_cache:
        _build_star_cache(count, seed)

    glPointSize(1.5)
    glBegin(GL_POINTS)
    for x, y, z, b, c in _star_cache:
        glColor3f(b, b, b * c)
        glVertex3f(x, y, z)
    glEnd()
    glPointSize(1.0)


def draw_label(text: str,
               x: float, y: float, z: float,
               r: float, g: float, b: float) -> None:
   
    glColor3f(r, g, b)
    glRasterPos3f(x, y + 1.5, z)
    for ch in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(ch))


def draw_axial_band(radius: float, tilt: float,
                    r: float, g: float, b: float) -> None:
   
    glColor4f(r * 0.7, g * 0.7, b * 0.7, 0.6)
    glPushMatrix()
    glRotatef(tilt, 0, 0, 1)
    glRotatef(90,   1, 0, 0)
    gluQuadricDrawStyle(_quad, GLU_LINE)
    gluCylinder(_quad, radius * 1.005, radius * 1.005, 0.01, 32, 1)
    glPopMatrix()
