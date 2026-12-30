"""Projection zoom lens, 5 elements, 22.28 to 24.5 mm, f/2.4 to 2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d10, d13
    1: (38.96, 23.29, 0.008659133),
    2: (32.35, 24.55, 0.01312688),
    3: (40.13, 23.29, 0.00990689),
    4: (33.53, 24.55, 0.01253231),
}


def rows(d2, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (151.9699, 1.0, 1.67003),  # 1
        (28.8932, d2, None),
        (112.4552, 10.88, 1.67003),
        (-51.2846, 1.55, None),
        (18.5322, 7.44, 1.7725),  # 5
        (26.8465, 5.34, None),
        (-26.2428, 5.12, 1.80809),
        (17.6779, 0.44, None),
        (24.6466, 3.17, 1.834),
        (-21.0161, d10, None),  # 10
        (INF, 1.05, 1.5168),
        (INF, 0.69, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9122043B2/example-1")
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
print(json.dumps(out))
