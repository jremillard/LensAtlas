"""Zoom lens, 15 elements, 12.8 to 761.35 mm, f/3.84 to 7.69. Optiland 0.7.1.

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
    1: (7.56, 213.47, 5.55),
    2: (123.02, 74.65, 28.91),
    3: (151.13, 4.96, 70.49),
}


def rows(d5, d10, d15):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (265.969, 2.5, 1.59551),  # 1
        (105.61, 15.18, 1.497),
        (-1129.443, 0.1, None),
        (119.915, 11.54, 1.43875),
        (726.523, d5, None),  # 5
        (-134.638, 1.5, 1.74949),
        (67.03, 2.77, None),
        (-55.539, 5.02, 1.84665),
        (-20.155, 1.5, 1.755),
        (104.632, d10, None),  # 10
        (104.584, 5.9, 1.755),
        (-119.291, 0.1, None),
        (40.853, 5.24, 1.84665),
        (24.97, 9.36, 1.497),
        (203.202, d15, None),  # 15
        (INF, 6.91, None),
        (-30.426, 1.2, 1.59551),
        (29.397, 3.43, 1.834),
        (-90.158, 7.39, None),
        (120.892, 1.8, 1.69679),  # 20
        (22.052, 8.0, None),
        (45.268, 3.81, 1.497),
        (-24.182, 0.1, None),
        (-742.863, 1.2, 1.804),
        (14.352, 4.04, 1.58144),  # 25
        (-88.498, 0.0, None),
        (INF, 4.0, 1.51633),
        (INF, 32.27, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079327B2/embodiment-2")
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
