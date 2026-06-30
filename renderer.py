import math

from OpenGL.GL  import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

import geometry as geo
from planet_data import PLANET_DATA
from state import S


# Lighting ──────────────────────────────────────────────────────────────────

def setup_lighting() -> None:
   
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)

    glLightfv(GL_LIGHT0, GL_POSITION, [0.0, 0.0, 0.0, 1.0])   # w=1 → point light
    glLightfv(GL_LIGHT0, GL_DIFFUSE,  [1.0, 0.95, 0.85, 1.0])  # warm white
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0,  1.0,  1.0])
    glLightfv(GL_LIGHT0, GL_AMBIENT,  [0.05, 0.05, 0.07, 1.0]) # very dim ambient

    # Distance attenuation: I = 1 / (kc + kl*d + kq*d²)
    glLightf(GL_LIGHT0, GL_CONSTANT_ATTENUATION,  0.8)
    glLightf(GL_LIGHT0, GL_LINEAR_ATTENUATION,    0.003)
    glLightf(GL_LIGHT0, GL_QUADRATIC_ATTENUATION, 0.00001)

    # Allow glColor* to control material diffuse + ambient automatically.
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

    glMaterialfv(GL_FRONT, GL_SPECULAR, [0.4, 0.4, 0.4, 1.0])
    glMateriali (GL_FRONT, GL_SHININESS, 40)

    glShadeModel(GL_SMOOTH)


# Sun ───────────────────────────────────────────────────────────────────────

def draw_sun(radius: float = 12.0) -> None:
    
    t = S.sim_time

    # Solid core
    glColor3f(1.0, 0.92, 0.20)
    geo.draw_sphere(radius, slices=40, stacks=20)

    # Animated corona — 4 progressively larger, more transparent layers
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE)   # additive blend for glow effect
    for layer in range(4):
        pulse = 0.5 + 0.5 * math.sin(t * 1.3 + layer * 1.1)
        r     = radius * (1.08 + layer * 0.07 + pulse * 0.03)
        alpha = 0.18  - layer * 0.04
        glColor4f(1.0, 0.60 + pulse * 0.15, 0.05, alpha)
        geo.draw_sphere(r, slices=24, stacks=12)
    glDisable(GL_BLEND)

    # Reset colour after additive blending
    glColor3f(1.0, 1.0, 1.0)


# Individual body ───────────────────────────────────────────────────────────

def _draw_body(bdata: dict, scale: float = 1.0) -> None:
    
    r, g, b = bdata["color"]
    radius  = bdata["radius"] * scale

    glColor3f(r, g, b)
    geo.draw_sphere(radius, wireframe=S.wireframe)
    geo.draw_axial_band(radius, bdata["tilt"], r, g, b)


def _draw_rings(bdata: dict, scale: float = 1.0) -> None:
    
    if not bdata.get("ring"):
        return
    r_base = bdata["radius"] * scale
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glDisable(GL_CULL_FACE)
    geo.draw_ring(r_base * 1.35, r_base * 2.3)
    glEnable(GL_CULL_FACE)
    glDisable(GL_BLEND)


# Hierarchical scene ────────────────────────────────────────────────────────

def draw_solar_system() -> None:
   
    t = S.sim_time

    # Level 0: Sun at origin ────────────────────────────────────────────────
    draw_sun()

    # Level 1: Planets ──────────────────────────────────────────────────────
    for idx, pdata in enumerate(PLANET_DATA):

        orbit_angle  = (t * pdata["orbit_spd"]) % 360.0
        planet_scale = S.planet_scales[idx]

        # Orbital path ring
        if S.show_orbits:
            is_selected = (S.selected_planet == idx)
            glColor3f(1.0, 0.8, 0.2) if is_selected else glColor3f(0.30, 0.32, 0.40)
            glLineWidth(2.0          if is_selected else 1.0)
            geo.draw_circle_xz(pdata["orbit_r"])
            glLineWidth(1.0)

        # PUSH planet frame ─────────────────────────────────────────────────
        glPushMatrix()

        glRotatef(orbit_angle,     0, 1, 0)   # 1. orbit around sun
        glTranslatef(pdata["orbit_r"], 0, 0)  # 2. move to orbital distance
        glRotatef(pdata["tilt"],   0, 0, 1)   # 3. axial tilt

        spin_angle = (t * pdata["spin"]) % 360.0
        glRotatef(spin_angle,      0, 1, 0)   # 4. self-rotation

        _draw_body(pdata, planet_scale)
        _draw_rings(pdata, planet_scale)

        # Undo self-rotation and tilt so the label always faces the camera
        glRotatef(-spin_angle,    0, 1, 0)
        glRotatef(-pdata["tilt"], 0, 0, 1)
        cr, cg, cb = pdata["color"]
        geo.draw_label(
            pdata["name"],
            0, pdata["radius"] * planet_scale + 1.2, 0,
            cr, cg, cb,
        )

        # Level 2: Moons (nested inside planet frame) ───────────────────────
        for mdata in pdata.get("moons", []):

            moon_angle = (t * mdata["orbit_spd"]) % 360.0

            if S.show_orbits:
                glColor3f(0.22, 0.25, 0.32)
                glLineWidth(0.8)
                geo.draw_circle_xz(mdata["orbit_r"])
                glLineWidth(1.0)

            # PUSH moon frame ───────────────────────────────────────────────
            glPushMatrix()

            glRotatef(moon_angle,      0, 1, 0)   # 1. orbit around planet
            glTranslatef(mdata["orbit_r"], 0, 0)  # 2. move to moon's distance
            glRotatef(mdata["tilt"],   0, 0, 1)   # 3. moon's axial tilt

            moon_spin = (t * mdata["spin"]) % 360.0
            glRotatef(moon_spin,       0, 1, 0)   # 4. moon self-rotation

            _draw_body(mdata)

            # Undo rotations so moon label faces camera
            glRotatef(-moon_spin,     0, 1, 0)
            glRotatef(-mdata["tilt"], 0, 0, 1)
            mr, mg, mb = mdata["color"]
            geo.draw_label(
                mdata["name"],
                0, mdata["radius"] + 0.8, 0,
                min(mr * 1.2, 1.0), min(mg * 1.2, 1.0), min(mb * 1.2, 1.0),
            )

            # POP moon frame ────────────────────────────────────────────────
            glPopMatrix()

        # POP planet frame ──────────────────────────────────────────────────
        glPopMatrix()


# HUD overlay ───────────────────────────────────────────────────────────────

def draw_hud() -> None:
   
    # Switch to 2-D orthographic projection ─────────────────────────────────
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, S.win_w, 0, S.win_h)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_DEPTH_TEST)
    glDisable(GL_LIGHTING)

    # Helper ────────────────────────────────────────────────────────────────
    def hud_text(x: float, y: float, text: str,
                 r: float = 0.85, g: float = 0.85, b: float = 0.85) -> None:
        glColor3f(r, g, b)
        glRasterPos2f(x, y)
        for ch in text:
            glutBitmapCharacter(GLUT_BITMAP_HELVETICA_12, ord(ch))

    # Title ─────────────────────────────────────────────────────────────────
    y = S.win_h - 20
    hud_text(10, y, "Hierarchical Solar System Simulator", 1.0, 0.85, 0.2)

    # Time info ─────────────────────────────────────────────────────────────
    y -= 20
    speed_str = f"Time Scale: {S.time_scale:+.2f}x"
    if S.paused:
        speed_str += "  [PAUSED]"
    hud_text(10, y, speed_str, 0.8, 1.0, 0.8)

    y -= 16
    hud_text(10, y, f"Sim Time: {S.sim_time:.1f} s", 0.7, 0.8, 1.0)

    # Controls list ─────────────────────────────────────────────────────────
    y -= 20
    hud_text(10, y, "Controls:", 1.0, 0.7, 0.3)
    controls = [
        "UP / DOWN     Speed up / slow down",
        "R             Reverse time",
        "P             Pause",
        "1 – 8         Select planet",
        "+  /  -       Scale selected planet",
        "A             Toggle orbit rings",
        "G             Toggle grid",
        "W             Wireframe",
        "F             Fullscreen",
        "ESC           Quit",
        "Drag L        Orbit camera",
        "Drag R/Scroll Zoom",
    ]
    for line in controls:
        y -= 15
        hud_text(10, y, line, 0.6, 0.65, 0.75)

    # Selected planet info ──────────────────────────────────────────────────
    if S.selected_planet >= 0:
        pd  = PLANET_DATA[S.selected_planet]
        sc  = S.planet_scales[S.selected_planet]
        txt = f"Selected: {pd['name']}   scale = {sc:.2f}×"
        hud_text(S.win_w // 2 - 90, S.win_h - 20, txt, 1.0, 0.9, 0.3)

    # Restore 3-D state ─────────────────────────────────────────────────────
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()
