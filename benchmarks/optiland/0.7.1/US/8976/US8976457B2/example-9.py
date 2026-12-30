"""Projection zoom lens, 17 elements, 57.411 to 42.121 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d18, d20, d41
    1: (57.302, 8.392, 0.7, 97.0, 0.176),
    2: (54.062, 57.246, 2.794, 49.292, 0.681),
    3: (51.414, 108.28, 0.7, 3.0, 0.869),
}


def rows(d9, d14, d18, d20, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (INF, 2.0, None),  # 1
        (179.657, 10.673, 1.5168),
        (2818.33, 0.908, None),
        (163.865, 8.355, 1.497),
        (69.865, 14.652, None),  # 5
        (554.85, 4.992, 1.497),
        (84.524, 15.094, None),
        (-163.428, 4.393, 1.59282),
        (120.018, d9, None),
        (-413.413, 4.539, 1.59551),  # 10
        (131.458, 2.059, None),
        (139.08, 14.362, 1.65159),
        (-116.702, 34.825, None),
        (INF, d14, None),
        (-147.924, 5.718, 1.6727),  # 15
        (-257.88, 16.342, None),
        (905.764, 6.592, 1.43875),
        (-153.416, d18, None),
        (271.499, 3.633, 1.43875),
        (106837.607, d20, None),  # 20
        (INF, 4.416, None),
        (-250.288, 3.308, 1.497),
        (103.469, 1.749, None),
        (97.931, 5.745, 1.834),
        (INF, 72.137, None),  # 25
        (-69.042, 4.073, 1.883),
        (194.604, 4.271, None),
        (285.343, 8.319, 1.497),
        (-90.182, 0.7, None),
        (168.747, 11.374, 1.497),  # 30
        (-91.474, 0.7, None),
        (143.773, 3.946, 1.8061),
        (67.759, 2.924, None),
        (74.315, 10.873, 1.497),
        (-569.009, 0.7, None),  # 35
        (151.49, 5.647, 1.497),
        (-2524.36, 19.0, None),
        (INF, 116.5, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8976457B2/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
