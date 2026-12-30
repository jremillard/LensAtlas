"""Zoom lens, 8 elements, 8.15 to 23.5 mm, f/2.8 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (14.25, 9.13, -0.01259384),
    2: (6.73, 14.25, -0.008293913),
    3: (2.5, 22.56, -0.001986483),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (14.139, 0.8, 1.83481),  # 1
        (6.043, 1.67, None),
        (-131.962, 0.8, 1.83481),
        (14.533, 0.79, None),
        (10.42, 1.47, 1.80518),  # 5
        (39.581, d6, None),
        (14.089, 1.39, 1.62299),
        (37.641, 0.2, None),
        (13.928, 1.47, 1.651),
        (68.598, 0.1, None),  # 10
        (6.341, 2.66, 1.60729),
        (-60.901, 0.8, 1.72825),
        (4.409, 0.41, None),
        (9.784, 1.47, 1.6727),
        (95.335, d15, None),  # 15
        (INF, 5.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155629A/example-6")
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
