"""Reproduction lens, 6 elements, 154.08 to 154.68 mm, f/5.5. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (9.221, 4.579, 7.93, 5.87, 568.1585),
    2: (4.684, 9.116, 10.606, 3.194, 509.6775),
    3: (1.05, 12.75, 12.75, 1.05, 373.7042),
    4: (3.194, 10.606, 9.116, 4.684, 237.7262),
    5: (5.793, 8.007, 4.709, 9.091, 180.5458),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-62.34, 3.0, 1.56732),  # 1
        (-1857.9, d2, None),
        (197.474, 10.55, 1.72),
        (-71.494, d4, None),
        (-49.16, 9.48, 1.76182),  # 5
        (-65.435, 0.3, None),
        (INF, 0.3, None),
        (65.435, 9.48, 1.76182),
        (49.16, d9, None),
        (71.494, 10.55, 1.72),  # 10
        (-197.474, d11, None),
        (1857.9, 3.0, 1.56732),
        (62.34, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4997265A/embodiment-12")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
