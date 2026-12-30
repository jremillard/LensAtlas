"""Zoom lens, 16 elements, 1 to 14.25 mm, f/1.4 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d32
    1: (0.17, 6.88, 0.32, 0.681983),
    2: (5.58, 0.42, 1.36, 0.687411),
    3: (6.41, 0.84, 0.12, 0.689751),
}


def rows(d5, d10, d13, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (20.167, 0.361, 1.80518),  # 1
        (7.454, 1.277, 1.62299),
        (-23.083, 0.024, None),
        (6.919, 0.566, 1.6968),
        (17.655, d5, None),  # 5
        (12.257, 0.156, 1.834),
        (2.102, 0.593, None),
        (-2.503, 0.12, 1.71299),
        (2.503, 0.457, 1.84666),
        (-20.82, d10, None),  # 10
        (-4.574, 0.144, 1.71999),
        (5.379, 0.349, 1.74077),
        (-42.424, d13, None),
        (196.11, 0.325, 1.60311),
        (-6.643, 0.018, None),  # 15
        (-86.24, 0.433, 1.56384),
        (-4.423, 0.12, None),
        (INF, 0.241, None),
        (4.392, 0.686, 1.60311),
        (-6.414, 0.1, None),  # 20
        (-4.317, 0.18, 1.80518),
        (9.508, 0.018, None),
        (2.567, 0.626, 1.62299),
        (23.255, 1.881, None),
        (-17.936, 0.108, 1.834),  # 25
        (1.754, 0.116, None),
        (5.109, 0.289, 1.51633),
        (-3.264, 0.018, None),
        (2.048, 0.373, 1.60342),
        (-32.184, 0.602, None),  # 30
        (INF, 0.722, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5095387A/example-2")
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
