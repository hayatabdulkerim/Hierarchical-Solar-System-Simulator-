# Hierarchical Solar System Simulator

## Project Team

| Name | ID Number |
|------|-----------|
| Hanna Alemayehu | UGR/2795/16 |
| Hayat Abdulkerim | UGR/0826/16 |
| Rediet Kifle | UGR/8926/16 |
| Yanet Abreham | UGR/0385/16 |

## Overview

This project is a real-time Solar System Simulator developed using **Python**, **PyOpenGL**, and **GLUT**. It demonstrates fundamental Computer Graphics concepts including hierarchical modeling, matrix transformations, lighting, camera control, and interactive rendering using the OpenGL fixed-function pipeline.

The simulator renders the Sun, planets, and moons in a hierarchical structure where child objects automatically inherit the transformations of their parent objects through OpenGL's matrix stack (`glPushMatrix` / `glPopMatrix`).

## Features

* Real-time planetary and lunar orbital motion
* Hierarchical transformation system
* Interactive orbit camera with zoom and rotation
* Adjustable simulation speed and time reversal
* Planet selection and scaling
* Orbital path visualization
* Wireframe and solid rendering modes
* Dynamic lighting model centered on the Sun
* Procedurally generated stars, grids, and geometry
* No external textures or 3D models required

## Technologies Used

* Python 3
* PyOpenGL
* GLUT (FreeGLUT)
* OpenGL Fixed-Function Pipeline (OpenGL 1.x)

## Installation

Install the required packages:

```bash
pip install PyOpenGL PyOpenGL_accelerate
```

Run the application:

```bash
cd solar_system
python main.py
```

## Project Structure

```text
solar_system/
├── main.py            # Application entry point
├── state.py           # Shared simulation state
├── planet_data.py     # Planet and moon data
├── camera.py          # Camera controls
├── geometry.py        # Drawing primitives
├── renderer.py        # Scene rendering
└── input_handler.py   # Keyboard and mouse input
```

## Controls

| Key       | Function                              |
| --------- | ------------------------------------- |
| Up / Down | Increase or decrease simulation speed |
| R         | Reverse time direction                |
| P         | Pause / Resume simulation             |
| 1 – 8     | Select planet                         |
| + / -     | Scale selected planet                 |
| A         | Toggle orbit paths                    |
| G         | Toggle grid                           |
| W         | Toggle wireframe mode                 |
| F         | Toggle fullscreen                     |
| ESC       | Exit application                      |

### Mouse Controls

* Left Drag: Rotate camera
* Right Drag: Zoom camera
* Scroll Wheel: Zoom in/out

## Learning Outcomes

This project demonstrates:

* Hierarchical modeling
* Matrix stack operations
* 3D transformations
* OpenGL rendering pipeline
* Lighting and material systems
* Interactive graphics programming

---

Developed as a 3rd Year Computer Graphics Capstone Project using Python and PyOpenGL.
