"""Zoom lens for a copying machine, 6 elements, 324.02 to 343.67 mm, f/11.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d9, d13
    1: (12.794, 7.101, 8.481, 11.414, 745.4334),
    2: (10.38, 9.515, 9.515, 10.38, 625.2476),
    3: (9.879, 10.016, 7.932, 11.963, 555.359),
    4: (12.702, 7.193, 5.04, 14.855, 457.8867),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (119.353, 12.713, 1.60311),  # 1
        (215.135, 20.758, None),
        (-153.704, 4.111, 1.60342),
        (232.473, d4, None),
        (-627.611, 8.2, 1.8155),  # 5
        (-125.154, d6, None),
        (INF, d7, None),
        (125.154, 8.2, 1.8155),
        (627.611, d9, None),
        (-232.473, 4.111, 1.60342),  # 10
        (153.704, 20.758, None),
        (-215.135, 12.713, 1.60311),
        (-119.353, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4514049A/embodiment-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
