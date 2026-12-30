"""Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d29
    1: (0.15, 4.67, 1.93, 0.658025),
    2: (3.67, 1.16, 1.29, 1.306966),
    3: (4.66, 0.17, 1.93, 0.653976),
}


def rows(d5, d13, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (11.963, 0.2, 1.84666),  # 1
        (5.577, 0.83, 1.603112),
        (-32.735, 0.03, None),
        (4.708, 0.47, 1.712995),
        (11.383, d5, None),  # 5
        (5.936, 0.1, 1.882997),
        (1.263, 0.48, None),
        (-3.161, 0.1, 1.882997),
        (9.936, 0.12, None),
        (3.118, 0.42, 1.84666),  # 10
        (-3.664, 0.05, None),
        (-2.699, 0.1, 1.772499),
        (-15.296, d13, None),
        (INF, 0.33, None),
        (8.688, 0.13, 1.603112),  # 15
        (3.001, 0.5, None),
        (3.873, 0.97, 1.60342),
        (-2.062, 0.15, 1.834807),
        (-5.553, d19, None),
        (-4.663, 0.33, 1.51633),  # 20
        (-2.972, 0.03, None),
        (7.814, 0.15, 1.84666),
        (2.629, 0.75, 1.48749),
        (-10.796, 0.03, None),
        (3.525, 0.5, 1.51633),  # 25
        (-23.335, 0.67, None),
        (INF, 0.42, 1.51633),
        (INF, 4.0, 1.60342),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963378A/example-5")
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
