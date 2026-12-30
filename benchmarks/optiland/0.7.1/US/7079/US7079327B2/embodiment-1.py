"""Zoom lens, 15 elements, 12.81 to 762.07 mm, f/3.84 to 7.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.64  # no value depends on it

POSITIONS = {  # d5, d10, d15
    1: (5.97, 205.76, 2.32),
    2: (112.5, 75.21, 26.33),
    3: (137.5, 9.68, 66.87),
}


def rows(d5, d10, d15):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (336.007, 3.0, 1.58144),  # 1
        (97.913, 17.39, 1.497),
        (-627.188, 0.1, None),
        (114.694, 11.18, 1.497),
        (742.008, d5, None),  # 5
        (-82.527, 1.74, 1.834),
        (63.127, 7.31, None),
        (-55.64, 10.88, 1.8466),
        (-18.609, 1.5, 1.74399),
        (125.082, d10, None),  # 10
        (163.213, 5.23, 1.755),
        (-105.762, 0.1, None),
        (47.955, 1.5, 1.8466),
        (31.09, 8.83, 1.497),
        (-783.299, d15, None),  # 15
        (INF, 4.0, None),
        (-32.866, 1.2, 1.6727),
        (-91.57, 2.55, 1.8466),
        (-48.902, 3.55, None),
        (37.379, 2.0, 1.8348),  # 20
        (51.526, 9.53, None),
        (53.021, 3.45, 1.497),
        (-49.97, 0.1, None),
        (57.335, 1.0, 1.8348),
        (10.626, 3.53, 1.62004),  # 25
        (19.815, 2.0, None),
        (INF, 4.0, 1.51633),
        (INF, 41.64, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079327B2/embodiment-1")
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
