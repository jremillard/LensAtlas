"""Zoom lens, 10 elements, 6.077 to 25.44 mm, f/2.88 to 4.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19
    1: (0.8, 16.77, 5.86, 2.85),
    2: (7.58, 8.74, 11.58, 2.0),
    3: (17.47, 2.72, 16.79, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.184, -0.000268124, 1.18191e-05, -6.84159e-07, 3.411e-08),
    13: (54.834, 0.000300332, 1.32075e-05, -4.529e-07, 3.024e-08),
    18: (0.0, -0.000183055, 2.3018e-06, 4.11592e-08, 0.0),
    19: (0.0, 0.000193838, -2.54879e-06, 8.28627e-08, 7.543e-10),
}  # fmt: skip


def rows(d4, d10, d17, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (31.079, 1.0, 1.92286),  # 1
        (22.683, 0.01, 1.56384),
        (22.683, 3.3, 1.83481),
        (105.363, d4, None),
        (41.865, 0.9, 2.0033),  # 5
        (7.769, 3.31, None),
        (-17.113, 0.85, 1.83481),
        (25.611, 0.82, None),
        (19.784, 2.2, 1.92286),
        (-39.912, d10, None),  # 10
        (INF, 1.0, None),
        (7.079, 2.0, 1.58313),
        (-52.845, 0.2, None),
        (8.26, 2.3, 1.48749),
        (-59.428, 0.21, None),  # 15
        (12.089, 0.8, 1.84666),
        (4.05, d17, None),
        (-35.202, 2.3, 1.58313),
        (-8.936, d19, None),
        (INF, 0.95, 1.54771),  # 20
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.99, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7333274B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
