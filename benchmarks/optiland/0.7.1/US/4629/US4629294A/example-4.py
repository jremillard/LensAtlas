"""Zoom lens, 16 elements, 29.2 to 84.1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d22, d28
    1: (1.792, 17.096, 1.223, 42.048331),
    2: (13.143, 8.456, 6.563, 51.048453),
    3: (20.845, 2.696, 10.123, 57.049098),
}


def rows(d6, d13, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (115.078, 2.0, 1.80518),  # 1
        (47.832, 1.7, None),
        (56.028, 8.5, 1.65844),
        (310.84, 0.1, None),
        (40.625, 8.0, 1.6968),  # 5
        (362.284, d6, None),
        (151.116, 1.1, 1.883),
        (14.907, 4.2, None),
        (-61.032, 3.4, 1.80518),
        (-14.342, 1.0, 1.863),  # 10
        (143.371, 1.84, None),
        (31.333, 3.0, 1.84666),
        (68.144, d13, None),
        (111.716, 2.5, 1.65844),
        (-62.708, 0.09, None),  # 15
        (37.955, 2.0, 1.72342),
        (199.391, 0.09, None),
        (17.971, 5.86, 1.51742),
        (-112.023, 4.65, 1.84666),
        (15.395, 2.2, None),  # 20
        (-164.076, 2.61, 1.67003),
        (-33.457, d22, None),
        (-38.543, 1.0, 1.7725),
        (60.111, 3.4, 1.51742),
        (-56.694, 0.1, None),  # 25
        (73.843, 6.0, 1.56883),
        (-20.682, 1.0, 1.72916),
        (-28.845, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629294A/example-4")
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
