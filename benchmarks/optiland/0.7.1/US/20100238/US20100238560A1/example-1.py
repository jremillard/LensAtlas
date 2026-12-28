"""US20100238560A1/example-1: zoom lens, 18 elements, 16.48 to 33.94 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d9, d14, d22, d30
    1: (16.48, 4.1, 28.97, 3.26, 12.46, 38.6),
    2: (24, 4.1, 11.94, 6, 5.96, 50.93),
    3: (33.94, 4.1, 2.09, 8.5, 1.21, 67.55),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    1: (0.0, -8.262e-06, 1.472e-08, -1.057e-11, 7.575e-15, -2.361e-18),
    2: (-0.983, -6.389e-06, -3.01e-08, 8.699e-11, 0.0, 0.0),
    7: (7.352, 1.862e-05, 1.672e-08, -3.678e-11, 0.0, 0.0),
    30: (11.401, 1.208e-05, 1.539e-08, -2.918e-11, 1.594e-13, 4.038e-18),
}


def rows(d9, d14, d22, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (64.361, 3.0, (1.7669, 46.85)),  # 1
        (14.627, 11.25, None),
        (-118.914, 1.55, (1.883, 40.76)),
        (261.338, 2.85, None),
        (-57.268, 1.5, (1.883, 40.76)),  # 5
        (52.742, 0.4, (1.55389, 38.09)),
        (96.287, 1.5, None),
        (42.407, 6.4, (1.69895, 30.13)),
        (-65.202, d9, None),
        (36.176, 1.05, (1.84666, 23.78)),  # 10
        (19.297, 4.95, (1.60342, 38.01)),
        (-121.274, 4.7, None),
        (65.31, 3.1, (1.51823, 58.93)),
        (-65.31, d14, None),
        (INF, 3.26, None),  # 15: stop
        (-137.621, 2.1, (1.70154, 41.17)),
        (-31.799, 1.0, (1.883, 40.76)),
        (35.395, 2.9, None),
        (-24.463, 0.8, (1.883, 40.76)),
        (-40.108, 0.15, None),  # 20
        (75.282, 2.7, (1.84666, 23.78)),
        (-61.234, d22, None),
        (29.863, 8.0, (1.49782, 82.51)),
        (-43.301, 1.1, (1.834, 37.16)),
        (75.908, 5.95, (1.49782, 82.51)),  # 25
        (-47.092, 0.15, None),
        (39.817, 1.1, (1.883, 40.76)),
        (20.5, 12.15, (1.48749, 70.41)),
        (-40.025, 1.6, (1.8061, 40.77)),
        (-72.448, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20100238560A1/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
