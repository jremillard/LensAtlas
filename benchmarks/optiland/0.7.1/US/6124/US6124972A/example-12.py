"""Zoom lens, 14 elements, 36.11 to 102 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d22, d28
    1: (2.0, 13.8, 5.8, 37.83213),
    2: (20.54, 6.16, 2.99, 48.298083),
    3: (28.4, 1.5, 2.44, 53.515779),
}


def rows(d5, d13, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (133.94, 2.6, 1.80518),  # 1
        (59.61, 7.9, 1.60311),
        (-524.63, 0.2, None),
        (43.75, 6.1, 1.51633),
        (168.13, d5, None),  # 5
        (86.79, 1.5, 1.804),
        (15.28, 5.0, None),
        (-36.46, 1.2, 1.804),
        (93.0, 0.5, None),
        (31.16, 3.8, 1.80518),  # 10
        (-38.98, 1.0, None),
        (-26.75, 1.3, 1.804),
        (-303.98, d13, None),
        (INF, 1.5, None),
        (32.69, 3.8, 1.6968),  # 15
        (-48.79, 0.2, None),
        (30.11, 2.7, 1.51633),
        (128.84, 2.4, None),
        (-23.2, 9.5, 1.80518),
        (107.11, 1.0, None),  # 20
        (-195.04, 3.4, 1.51742),
        (-20.35, d22, None),
        (48.8, 4.4, 1.56732),
        (-28.31, 3.0, None),
        (-24.34, 1.6, 1.834),  # 25
        (-39.82, 2.0, None),
        (-19.38, 1.8, 1.834),
        (-35.59, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124972A/example-12")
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
