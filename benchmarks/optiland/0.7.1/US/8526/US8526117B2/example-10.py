"""US8526117B2/example-10: zoom lens, 14 elements, 5.01 to 100.05 mm, f/1.85 to 3.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (5.01, 1.85, 34.72, 1.11, 31.34, 29.66, 3.55, 4.2, 7.3),
    2: (28.03, 3.07, 7.06, 22.49, 9.96, 15.55, 17.66, 4.76, 1.92),
    3: (100.05, 3.5, 1.99, 30.0, 2.45, 2.5, 30.71, 7.19, 3.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0648279, -1.28952e-05, 6.60944e-09, -7.46413e-11),
    16: (0.0, 2.32717e-05, 2.26643e-08, 0.0),
    23: (0.0, 4.65118e-05, 3.72789e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (81.746, 1.3, (1.99449, 25.9)),  # 1
        (39.938, 6.88, (1.72201, 54.9)),
        (666.31, 0.15, None),
        (37.594, 5.7, (1.72849, 54.7)),
        (122.752, d5, None),  # 5
        (109.949, 0.9, (1.81209, 40.2)),
        (11.262, 4.13, None),
        (-571.7, 4.0, (1.68226, 56.4)),
        (32.224, 3.01, None),
        (-20.124, 0.43, (1.70971, 55.4)),  # 10
        (130.05, 0.15, None),
        (46.0, 2.43, (1.94595, 18)),
        (-66.407, d13, None),
        (INF, d14, None),  # 14: stop
        (16.616, 4.13, (1.48749, 70.4)),  # 15
        (-81.195, 8.36, None),
        (20.867, 0.8, (1.82118, 24.8)),
        (11.026, 1.0, None),
        (12.283, 5.51, (1.48749, 70.4)),
        (-58.839, d20, None),  # 20
        (-58.485, 0.87, (1.84666, 23.8)),
        (-31.732, 1.0, (1.58313, 59.4)),
        (13.983, d23, None),
        (18.347, 4.31, (1.6968, 55.5)),
        (-12.215, 0.8, (1.84666, 23.8)),  # 25
        (-21.949, d26, None),
        (INF, 1.94, (1.51633, 64.1)),
        (INF, 1.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526117B2/example-10")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
