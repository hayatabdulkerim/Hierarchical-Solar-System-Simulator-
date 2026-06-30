import math

from OpenGL.GL  import *
from OpenGL.GLU import *

from state import S


# Constants ─────────────────────────────────────────────────────────────────

FOV_Y    = 45.0    # Vertical field-of-view in degrees
Z_NEAR   = 0.5     # Near clip plane  (scene units)
Z_FAR    = 2000.0  # Far clip plane   (scene units)

CAM_DIST_MIN = 30.0
CAM_DIST_MAX = 900.0
CAM_PITCH_MIN = -89.0
CAM_PITCH_MAX =  89.0


# Public functions ──────────────────────────────────────────────────────────

def apply_projection(win_w: int, win_h: int) -> None:
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    aspect = win_w / max(win_h, 1)
    gluPerspective(FOV_Y, aspect, Z_NEAR, Z_FAR)


def apply_view() -> None:
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    pitch_rad = math.radians(S.cam_pitch)
    yaw_rad   = math.radians(S.cam_yaw)

    eye_x = S.cam_dist * math.cos(pitch_rad) * math.sin(yaw_rad)
    eye_y = S.cam_dist * math.sin(pitch_rad)
    eye_z = S.cam_dist * math.cos(pitch_rad) * math.cos(yaw_rad)

    gluLookAt(
        eye_x, eye_y, eye_z,   # eye position
        0.0,   0.0,   0.0,     # look-at target (the sun)
        0.0,   1.0,   0.0,     # up vector
    )


def clamp_camera() -> None:
    S.cam_pitch = max(CAM_PITCH_MIN, min(CAM_PITCH_MAX, S.cam_pitch))
    S.cam_dist  = max(CAM_DIST_MIN,  min(CAM_DIST_MAX,  S.cam_dist))
