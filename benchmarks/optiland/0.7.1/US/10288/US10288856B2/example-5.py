"""US10288856B2/example-5: zoom lens, 22 elements, 4.85 to 174.58 mm, f/1.66 to 3.94. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d10, d18, d26, d31
    1: (4.85, 1.66, 33.21, 0.6, 56.92, 20.11, 5.23),
    2: (28.43, 3.08, 6.145, 38.31, 19.21, 8.13, 17.21),
    3: (174.58, 3.94, 1.015, 55.57, 1.95, 20.82, 4.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 4.86995e-05, -2.73048e-07, 1.37129e-10),
    19: (0.0, -2.45309e-05, 2.79409e-08, 0.0),
    20: (0.0, 2.17978e-05, 2.23538e-08, 0.0),
}  # fmt: skip


def rows(d10, d18, d26, d31):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (799.087, 1.46, (1.755, 52.32)),  # 1
        (73.082, 11.03, (1.43875, 94.93)),
        (-196.994, 0.1, None),
        (190.389, 1.0, (1.64, 60.08)),
        (59.832, 9.9, (1.43875, 94.93)),  # 5
        (-1455.027, 1.76, None),
        (61.714, 7.26, (1.43875, 94.93)),
        (-450.325, 0.1, None),
        (48.732, 5.42, (1.43875, 94.93)),
        (154.746, d10, None),  # 10
        (71.659, 1.0, (1.76802, 49.24)),
        (7.802, 5.32, None),
        (-11.8, 0.52, (1.497, 81.54)),
        (14.336, 3.0, (1.801, 34.97)),
        (-147.578, 1.35, None),  # 15
        (-16.733, 0.5, (1.43875, 94.93)),
        (141.49, 1.87, (1.64, 60.08)),
        (-27.698, d18, None),
        (25.707, 5.0, (1.497, 81.54)),
        (-31.153, 1.0, None),  # 20
        (INF, 1.0, None),  # 21: stop
        (218.223, 0.7, (1.6516, 58.55)),
        (20.813, 5.3, (1.43875, 94.93)),
        (-24.583, 0.2, None),
        (-133.726, 0.6, (1.64, 60.08)),  # 25
        (29.637, d26, None),
        (21.438, 3.2, (1.43875, 94.93)),
        (-26.607, 0.5, None),
        (25.184, 3.2, (1.43875, 94.93)),
        (-21.7, 0.6, (1.72916, 54.68)),  # 30
        (55.0, d31, None),
        (41.612, 0.6, (1.72916, 54.68)),
        (7.442, 3.0, (1.51633, 64.14)),
        (-65.545, 0.5, None),
        (17.159, 0.8, (1.6779, 55.34)),  # 35
        (7.5, 2.5, (1.43875, 94.93)),
        (-112.34, 4.32, None),
        (INF, 2.12, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10288856B2/example-5")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
