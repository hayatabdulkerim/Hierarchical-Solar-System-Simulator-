

PLANET_DATA = [
    # ── Mercury ──────────────────────────────────────────────────────────────
    dict(
        name="Mercury", orbit_r=28, orbit_spd=4.74, tilt=0.03, spin=10.8,
        radius=1.2, color=(0.76, 0.70, 0.64), ring=False,
        moons=[],
    ),

    # ── Venus ─────────────────────────────────────────────────────────────────
    dict(
        name="Venus", orbit_r=40, orbit_spd=3.50, tilt=177.4, spin=-6.5,
        radius=2.1, color=(0.90, 0.75, 0.45), ring=False,
        moons=[],
    ),

    # ── Earth ─────────────────────────────────────────────────────────────────
    dict(
        name="Earth", orbit_r=55, orbit_spd=2.98, tilt=23.44, spin=360.0,
        radius=2.2, color=(0.25, 0.45, 0.85), ring=False,
        moons=[
            dict(name="Moon", orbit_r=6.0, orbit_spd=13.4, tilt=5.1, spin=13.4,
                 radius=0.6, color=(0.80, 0.80, 0.78), ring=False),
        ],
    ),

    # ── Mars ──────────────────────────────────────────────────────────────────
    dict(
        name="Mars", orbit_r=72, orbit_spd=2.41, tilt=25.19, spin=350.9,
        radius=1.7, color=(0.78, 0.33, 0.18), ring=False,
        moons=[
            dict(name="Phobos", orbit_r=4.0, orbit_spd=30.0, tilt=1.0, spin=30.0,
                 radius=0.35, color=(0.60, 0.50, 0.42), ring=False),
            dict(name="Deimos", orbit_r=6.5, orbit_spd=15.0, tilt=1.8, spin=15.0,
                 radius=0.25, color=(0.58, 0.50, 0.44), ring=False),
        ],
    ),

    # ── Jupiter ───────────────────────────────────────────────────────────────
    dict(
        name="Jupiter", orbit_r=100, orbit_spd=1.31, tilt=3.13, spin=870.0,
        radius=6.5, color=(0.82, 0.68, 0.52), ring=False,
        moons=[
            dict(name="Io",       orbit_r=10, orbit_spd=20.3, tilt=0.0, spin=20.3,
                 radius=0.6, color=(0.85, 0.75, 0.30), ring=False),
            dict(name="Europa",   orbit_r=14, orbit_spd=14.0, tilt=0.1, spin=14.0,
                 radius=0.55, color=(0.72, 0.62, 0.50), ring=False),
            dict(name="Ganymede", orbit_r=20, orbit_spd=9.0,  tilt=0.2, spin=9.0,
                 radius=0.9, color=(0.62, 0.58, 0.52), ring=False),
            dict(name="Callisto", orbit_r=28, orbit_spd=5.5,  tilt=0.0, spin=5.5,
                 radius=0.85, color=(0.48, 0.44, 0.40), ring=False),
        ],
    ),

    # ── Saturn ────────────────────────────────────────────────────────────────
    dict(
        name="Saturn", orbit_r=140, orbit_spd=0.97, tilt=26.73, spin=810.0,
        radius=5.5, color=(0.88, 0.80, 0.58), ring=True,
        moons=[
            dict(name="Titan",     orbit_r=18, orbit_spd=5.6,  tilt=0.3, spin=5.6,
                 radius=1.0, color=(0.78, 0.65, 0.40), ring=False),
            dict(name="Enceladus", orbit_r=11, orbit_spd=11.0, tilt=0.0, spin=11.0,
                 radius=0.4, color=(0.92, 0.92, 0.92), ring=False),
        ],
    ),

    # ── Uranus ────────────────────────────────────────────────────────────────
    dict(
        name="Uranus", orbit_r=175, orbit_spd=0.68, tilt=97.77, spin=501.0,
        radius=4.0, color=(0.53, 0.80, 0.87), ring=True,
        moons=[
            dict(name="Miranda", orbit_r=8,  orbit_spd=14.0, tilt=4.0, spin=14.0,
                 radius=0.3, color=(0.70, 0.68, 0.66), ring=False),
            dict(name="Ariel",   orbit_r=12, orbit_spd=9.0,  tilt=0.0, spin=9.0,
                 radius=0.45, color=(0.72, 0.70, 0.68), ring=False),
        ],
    ),

    # ── Neptune ───────────────────────────────────────────────────────────────
    dict(
        name="Neptune", orbit_r=210, orbit_spd=0.54, tilt=28.32, spin=536.0,
        radius=3.8, color=(0.25, 0.40, 0.85), ring=False,
        moons=[
            dict(name="Triton", orbit_r=12, orbit_spd=-7.0, tilt=157.0, spin=-7.0,
                 radius=0.7, color=(0.68, 0.70, 0.72), ring=False),
        ],
    ),
]
