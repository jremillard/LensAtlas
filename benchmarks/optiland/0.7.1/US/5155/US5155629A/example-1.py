"""Zoom lens, 7 elements, 8.15 to 23.5 mm, f/2.8 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (11.97, 6.44, 0.001213),
    2: (5.91, 11.48, 0.024117),
    3: (2.5, 19.68, 0.046785),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (10.707, 0.8, 1.83481),  # 1
        (5.583, 1.8, None),
        (288.549, 0.8, 1.83481),
        (10.901, 0.76, None),
        (8.839, 1.58, 1.80518),  # 5
        (20.856, d6, None),
        (10.186, 2.16, 1.48749),
        (-23.485, 0.1, None),
        (6.789, 3.02, 1.72),
        (-8.139, 2.29, 1.834),  # 10
        (4.14, 0.85, None),
        (7.092, 1.82, 1.56873),
        (-281.149, d13, None),
        (INF, 5.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155629A/example-1")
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
