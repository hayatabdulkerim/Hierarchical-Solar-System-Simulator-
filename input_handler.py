import sys

from OpenGL.GL  import *
from OpenGL.GLUT import *

from state import S
from camera import clamp_camera
from planet_data import PLANET_DATA

# Time scale helpers──────────────────────────────────────────────────────

_TS_STEP = 0.25
_TS_MAX  = 20.0
_TS_MIN  = 0.25    # Minimum magnitude when running forward


def _increase_time_scale() -> None:
    if S.time_scale >= 0:
        S.time_scale = min(S.time_scale + _TS_STEP, _TS_MAX)
    else:
        # Approaching zero from negative side
        new = S.time_scale + _TS_STEP
        S.time_scale = new if new < 0 else _TS_MIN


def _decrease_time_scale() -> None:
    if S.time_scale > 0:
        new = S.time_scale - _TS_STEP
        S.time_scale = max(new, _TS_MIN)
    else:
        S.time_scale = max(S.time_scale - _TS_STEP, -_TS_MAX)


# Keyboard callbacks──────────────────────────────────────────────────────

def on_key(key: bytes, x: int, y: int) -> None:
    
    # Normalise to a Python str character
    k = key.decode("utf-8", errors="ignore") if isinstance(key, bytes) else key

    if k == "\x1b":        # ESC
        sys.exit(0)

    elif k.lower() == "p":
        S.paused = not S.paused

    elif k.lower() == "r":
        S.time_scale *= -1

    elif k.lower() == "a":
        S.show_orbits = not S.show_orbits

    elif k.lower() == "g":
        S.show_grid = not S.show_grid

    elif k.lower() == "w":
        S.wireframe = not S.wireframe
        glPolygonMode(GL_FRONT_AND_BACK, GL_LINE if S.wireframe else GL_FILL)

    elif k.lower() == "f":
        S.fullscreen = not S.fullscreen
        if S.fullscreen:
            glutFullScreen()
        else:
            glutReshapeWindow(1280, 720)
            glutPositionWindow(100, 100)

    elif k in ("+", "="):
        if S.selected_planet >= 0:
            S.planet_scales[S.selected_planet] = min(
                S.planet_scales[S.selected_planet] * 1.15, 8.0
            )

    elif k in ("-", "_"):
        if S.selected_planet >= 0:
            S.planet_scales[S.selected_planet] = max(
                S.planet_scales[S.selected_planet] / 1.15, 0.2
            )

    elif k.isdigit():
        idx = int(k) - 1
        if 0 <= idx < len(PLANET_DATA):
            # Toggle: pressing the same key again deselects
            S.selected_planet = idx if S.selected_planet != idx else -1

    glutPostRedisplay()


def on_special_key(key: int, x: int, y: int) -> None:
    
    if key == GLUT_KEY_UP:
        _increase_time_scale()
    elif key == GLUT_KEY_DOWN:
        _decrease_time_scale()

    glutPostRedisplay()


# Mouse callbacks─────────────────────────────────────────────────────────

def on_mouse_button(button: int, state: int, x: int, y: int) -> None:
   
    if button == GLUT_LEFT_BUTTON:
        if state == GLUT_DOWN:
            S.drag_btn   = "left"
            S.drag_ox    = x
            S.drag_oy    = y
            S.drag_yaw0  = S.cam_yaw
            S.drag_pitch0 = S.cam_pitch
        else:
            S.drag_btn = None

    elif button == GLUT_RIGHT_BUTTON:
        if state == GLUT_DOWN:
            S.drag_btn  = "right"
            S.drag_ox   = x
            S.drag_oy   = y
            S.drag_dist0 = S.cam_dist
        else:
            S.drag_btn = None

    # GLUT maps scroll wheel to virtual buttons 3 (up) and 4 (down)
    elif button == 3:
        S.cam_dist *= 0.93
    elif button == 4:
        S.cam_dist *= 1.07

    clamp_camera()
    glutPostRedisplay()


def on_mouse_motion(x: int, y: int) -> None:
    
    if S.drag_btn == "left":
        dx = x - S.drag_ox
        dy = y - S.drag_oy
        S.cam_yaw   = S.drag_yaw0   + dx * 0.4
        S.cam_pitch = S.drag_pitch0 - dy * 0.3

    elif S.drag_btn == "right":
        dy = y - S.drag_oy
        S.cam_dist = S.drag_dist0 + dy * 0.8

    clamp_camera()
    glutPostRedisplay()
