"""Zoom lens, 13 elements, 8.3 to 45.84 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d26
    1: (2.114, 22.838, 13.701, 3.8, 4.135492),
    2: (20.039, 4.914, 1.068, 16.433, 4.137835),
}


def rows(d5, d10, d11, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (126.02, 1.6, 1.80518),  # 1
        (41.71, 5.5, 1.60311),
        (-82.7, 0.15, None),
        (26.94, 2.8, 1.62299),
        (52.37, d5, None),  # 5
        (-126.0, 1.0, 1.7725),
        (16.21, 2.88, None),
        (-24.86, 1.0, 1.6968),
        (16.83, 3.5, 1.84666),
        (886.33, d10, None),  # 10
        (INF, d11, None),
        (101.08, 3.2, 1.713),
        (-32.81, 0.15, None),
        (32.19, 4.6, 1.6968),
        (-24.48, 1.0, 1.84666),  # 15
        (-280.56, d16, None),
        (-18.73, 1.0, 1.60311),
        (339.07, 7.01, None),
        (62.92, 4.3, 1.6968),
        (-26.84, 0.15, None),  # 20
        (19.5, 1.0, 1.84666),
        (11.89, 1.41, None),
        (18.74, 4.3, 1.713),
        (-91.08, 5.0, None),
        (INF, 5.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-7")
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
