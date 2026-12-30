"""Zoom projection lens, 8 elements, 104.43 to 167.1 mm, f/3.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d15, d17
    1: (47.03, 0.0, 198.0, 16.1505),
    2: (24.9, 33.87, 198.0, 16.16325),
    3: (5.54, 81.29, 198.0, 16.17693),
}


def rows(d6, d14, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (157.88, 3.9, 1.51633),  # 1
        (49.5, 33.53, None),
        (549.66, 3.1, 1.65844),
        (76.47, 4.81, None),
        (65.45, 5.97, 1.80518),  # 5
        (110.57, d6, None),
        (131.88, 7.13, 1.70154),
        (-161.17, 30.31, None),
        (-48.44, 2.5, 1.80518),
        (921.44, 12.16, None),  # 10
        (-180.91, 9.42, 1.62299),
        (-50.47, 0.2, None),
        (636.66, 6.88, 1.62299),
        (-144.51, d14, None),
        (INF, d15, None),  # 15
        (140.0, 12.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5550679A/example-3")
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
