"""Zoom lens, 16 elements, 81.63 to 196 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d8, d15, d20, d29
    1: (2.81, 32.51, 7.72, 47.485161),
    2: (23.7, 18.04, 1.3, 47.488964),
    3: (32.73, 2.25, 8.06, 47.485773),
}


def rows(d8, d15, d20, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (105.083, 5.95, 1.497),  # 1
        (208.772, 0.2, None),
        (129.5, 3.0, 1.78472),
        (79.734, 13.86, None),
        (91.263, 10.66, 1.43875),  # 5
        (-607.556, 0.1, None),
        (84.915, 8.39, 1.497),
        (1637.523, d8, None),
        (-3983.565, 2.0, 1.51633),
        (37.251, 7.01, None),  # 10
        (-109.148, 1.5, 1.6968),
        (39.495, 6.39, 1.80518),
        (1453.456, 3.4, None),
        (-61.336, 1.6, 1.804),
        (-210.43, d15, None),  # 15
        (681.629, 4.16, 1.6968),
        (-92.242, 0.2, None),
        (106.306, 6.83, 1.51633),
        (-68.751, 1.7, 1.80518),
        (-241.65, d20, None),  # 20
        (43.113, 5.89, 1.497),
        (254.971, 0.1, None),
        (31.776, 4.88, 1.48749),
        (62.883, 2.5, 1.80518),
        (60.494, 7.88, None),  # 25
        (69.278, 2.06, 1.83481),
        (22.314, 38.09, None),
        (53.028, 4.66, 1.48749),
        (1621.579, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572276A/table-1")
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
