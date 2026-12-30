"""Zoom lens, 9 elements, 6.23 to 11.84 mm, f/3.91 to 3.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16, d18
    1: (0.49, 6.89, 2.0, 5.84, 0.700568),
    2: (3.33, 4.04, 1.58, 6.26, 0.701458),
    3: (6.17, 1.2, 1.26, 6.58, 0.700326),
}


def rows(d3, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (16.316, 0.7, 1.84666),  # 1
        (11.335, 2.77, 1.804),
        (74.097, d3, None),
        (23.053, 0.5, 1.834),
        (4.849, 2.16, None),  # 5
        (-11.431, 0.5, 1.48749),
        (6.428, 1.88, 1.84666),
        (114.773, d8, None),
        (INF, 0.7, None),
        (4.99, 1.91, 1.70154),  # 10
        (-3.997, 1.87, 1.84666),
        (5.633, 0.2, None),
        (18.477, 1.01, 1.84666),
        (-16.287, d14, None),
        (25.923, 1.26, 1.883),  # 15
        (-15.415, d16, None),
        (INF, 2.21, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106521B2/embodiment-2")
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
