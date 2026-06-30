from planet_data import PLANET_DATA


class SimulationState:
    # ── Time ──────────────────────────────────────────────────────────────────
    time_scale: float = 1.0      # multiplier — negative = reversed
    paused:     bool  = False
    sim_time:   float = 0.0      # accumulated simulation seconds
    last_real:  float = 0.0      # wall-clock timestamp of previous idle tick

    # ── Camera ────────────────────────────────────────────────────────────────
    cam_yaw:   float = 30.0      # horizontal orbit angle (degrees)
    cam_pitch: float = 25.0      # vertical tilt angle   (degrees, clamped ±89)
    cam_dist:  float = 280.0     # distance from origin   (scene units)

    # Drag bookkeeping (set by mouse handler, read by motion handler)
    drag_btn:    object = None   # 'left' | 'right' | None
    drag_ox:     int   = 0       # cursor X at drag start
    drag_oy:     int   = 0       # cursor Y at drag start
    drag_yaw0:   float = 0.0     # cam_yaw at drag start
    drag_pitch0: float = 0.0     # cam_pitch at drag start
    drag_dist0:  float = 0.0     # cam_dist at drag start

    # ── Render flags ──────────────────────────────────────────────────────────
    show_orbits: bool = True
    show_grid:   bool = True
    wireframe:   bool = False
    fullscreen:  bool = False

    # ── Interaction ───────────────────────────────────────────────────────────
    selected_planet: int  = -1   # -1 = none; 0–7 = index into PLANET_DATA

    # Per-planet size multiplier applied on top of the body's base radius.
    # Initialised to 1.0 for every planet; the user can change these at runtime.
    planet_scales: list = None

    # ── Window ────────────────────────────────────────────────────────────────
    win_w: int = 1280
    win_h: int = 720

    def __init__(self):
        self.planet_scales = [1.0] * len(PLANET_DATA)


# One shared instance — import this everywhere
S = SimulationState()
