import sys
import time

try:
    from OpenGL.GL   import *
    from OpenGL.GLU  import *
    from OpenGL.GLUT import *
except ImportError:
    print(
        "ERROR: PyOpenGL not found.\n"
        "Install it with:  pip install PyOpenGL PyOpenGL_accelerate"
    )
    sys.exit(1)

# ── Local modules ─────────────────────────────────────────────────────────────
from state         import S
from geometry      import init_quadric
from camera        import apply_projection, apply_view
from renderer      import setup_lighting, draw_solar_system, draw_hud
from input_handler import on_key, on_special_key, on_mouse_button, on_mouse_motion
import geometry as geo


# ── GLUT callbacks ────────────────────────────────────────────────────────────

def display() -> None:
    
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # 3-D scene
    apply_projection(S.win_w, S.win_h)
    apply_view()

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    geo.draw_stars()

    if S.show_grid:
        geo.draw_grid()

    draw_solar_system()

    # 2-D HUD on top
    draw_hud()

    glutSwapBuffers()


def idle() -> None:
 
    now = time.time()

    # Guard against a zero dt on the very first tick
    if S.last_real == 0.0:
        S.last_real = now

    dt = min(now - S.last_real, 0.1)   # cap at 100 ms
    S.last_real = now

    if not S.paused:
        S.sim_time += dt * S.time_scale

    glutPostRedisplay()


def reshape(w: int, h: int) -> None:
    
    S.win_w = w
    S.win_h = max(h, 1)
    glViewport(0, 0, S.win_w, S.win_h)


# ── Initialisation ────────────────────────────────────────────────────────────

def _init_gl() -> None:
    
    glClearColor(0.01, 0.01, 0.04, 1.0)   # near-black space background

    glEnable(GL_DEPTH_TEST)
    glDepthFunc(GL_LEQUAL)

    glEnable(GL_POINT_SMOOTH)
    glEnable(GL_LINE_SMOOTH)
    glHint(GL_LINE_SMOOTH_HINT, GL_NICEST)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glEnable(GL_CULL_FACE)
    glCullFace(GL_BACK)


def main() -> None:
    
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(S.win_w, S.win_h)
    glutInitWindowPosition(100, 50)
    glutCreateWindow(b"Hierarchical Solar System Simulator")

    _init_gl()
    setup_lighting()
    init_quadric()           # must be after glutCreateWindow

    S.last_real = time.time()

    # ── Register callbacks ────────────────────────────────────────────────────
    glutDisplayFunc (display)
    glutReshapeFunc (reshape)
    glutIdleFunc    (idle)
    glutKeyboardFunc(on_key)
    glutSpecialFunc (on_special_key)
    glutMouseFunc   (on_mouse_button)
    glutMotionFunc  (on_mouse_motion)

    print("=" * 60)
    print("  Hierarchical Solar System Simulator")
    print("  3rd Year Computer Graphics Capstone")
    print("=" * 60)
    print("  Controls:")
    print("    UP/DOWN   Speed up / slow down time")
    print("    R         Reverse time")
    print("    P         Pause")
    print("    1–8       Select planet")
    print("    +/-       Scale selected planet")
    print("    A         Toggle orbit rings")
    print("    G         Toggle ecliptic grid")
    print("    W         Wireframe mode")
    print("    F         Fullscreen")
    print("    ESC       Quit")
    print("    Drag L    Orbit camera")
    print("    Drag R / Scroll   Zoom")
    print("=" * 60)

    glutMainLoop()


if __name__ == "__main__":
    main()
