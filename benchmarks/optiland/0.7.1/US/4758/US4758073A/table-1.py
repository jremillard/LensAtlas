"""Zoom lens, 15 elements, 74 to 196.26 mm, f/2.86 to 4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d27
    1: (3.67, 39.19, 37.77928),
    2: (10.24, 16.31, 51.99031),
    3: (13.86, 0.5, 62.43563),
}


def rows(d5, d10, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (57.79, 3.0, 1.805),  # 1
        (36.55, 12.2, 1.564),
        (-203.97, 0.1, None),
        (73.11, 4.0, 1.658),
        (147.31, d5, None),  # 5
        (5646.19, 2.0, 1.773),
        (39.02, 6.2, None),
        (-44.79, 2.0, 1.713),
        (36.71, 6.0, 1.805),
        (1391.85, d10, None),  # 10
        (118.44, 5.0, 1.487),
        (-202.53, 0.1, None),
        (66.67, 4.0, 1.702),
        (228.83, 0.1, None),
        (45.89, 8.0, 1.487),  # 15
        (-73.04, 1.5, 1.785),
        (180.77, 3.43, None),
        (INF, 20.08, None),
        (37.07, 4.0, 1.487),
        (73.88, 1.8, 1.575),  # 20
        (31.01, 1.2, None),
        (49.17, 5.0, 1.517),
        (-58.36, 11.66, None),
        (-27.51, 1.8, 1.773),
        (438.24, 0.1, None),  # 25
        (120.08, 3.5, 1.805),
        (-377.0, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4758073A/table-1")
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
