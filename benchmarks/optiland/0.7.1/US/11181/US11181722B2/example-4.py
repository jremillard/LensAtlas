"""Projection zoom lens, 21 elements, 28.59 to 36.852 mm, f/2.5 to 2.534. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 30
EPD = 1.0  # no value depends on it

POSITIONS = {  # d16, d18, d23, d30, d44
    1: (21.015, 70.71, 3.498, 43.52, 20.726),
    2: (33.931, 49.943, 11.04, 38.435, 26.122),
    3: (42.114, 33.357, 20.456, 31.24, 32.303),
}


def rows(d16, d18, d23, d30, d44):
    """Surfaces 1 to 48: radius, thickness, index."""
    return [
        (166.631, 8.8, 1.72342),  # 1
        (86.345, 29.13, None),
        (257.983, 7.4, 1.72342),
        (91.15, 29.155, None),
        (149.674, 25.531, 1.834),  # 5
        (-264.723, 0.3, None),
        (984.697, 5.4, 1.7859),
        (81.564, 21.315, None),
        (-719.084, 7.0, 1.54072),
        (-337.848, 7.404, None),  # 10
        (113.0, 4.6, 1.7552),
        (78.142, 2.589, None),
        (81.329, 29.455, 1.51633),
        (-99.833, 0.3, None),
        (-309.03, 3.8, 1.497),  # 15
        (106.787, d16, None),
        (-169.902, 3.2, 1.497),
        (81.054, d18, None),
        (INF, 15.0, None),
        (134.765, 7.0, 1.51633),  # 20
        (-252.058, 0.3, None),
        (122.381, 5.5, 1.8061),
        (1949.511, d23, None),
        (-181.609, 3.2, 1.437),
        (60.264, 8.63, None),  # 25
        (-82.925, 3.2, 1.437),
        (111.289, 1.213, None),
        (86.169, 8.0, 1.53172),
        (-112.121, 10.0, None),
        (INF, d30, None),  # 30
        (106.816, 9.885, 1.497),
        (-101.838, 8.666, None),
        (-65.26, 2.8, 1.883),
        (193.485, 15.0, None),
        (231.21, 10.33, 1.497),  # 35
        (-85.267, 0.3, None),
        (138.813, 10.619, 1.437),
        (-117.874, 0.6, None),
        (260.561, 3.3, 1.883),
        (67.885, 10.0, None),  # 40
        (115.518, 8.183, 1.437),
        (INF, 10.0, None),
        (86.285, 10.425, 1.497),
        (-466.146, d44, None),
        (INF, 116.5, 1.5168),  # 45
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),
        (INF, 0.5, None),  # 48
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11181722B2/example-4")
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
