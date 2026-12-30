"""Microfilm projection zoom lens, 14.5 to 16.2 times. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d4, d15, d17, d19
    1: (22.932, 9.0, 3.0, 3.0, 9.0, 996.038),
    2: (25.043, 6.0, 6.0, 6.0, 6.0, 993.927),
    3: (27.171, 3.0, 9.0, 9.0, 3.0, 991.799),
}


def rows(d2, d4, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-174.2, 4.0, 1.511),  # 1
        (271.05, d2, None),
        (86.004, 6.5, 1.511),
        (-188.7, d4, None),
        (57.73, 6.5, 1.719),  # 5
        (537.113, 0.7, None),
        (31.501, 7.51, 1.658),
        (-97.481, 2.84, 1.636),
        (22.15, 6.13, None),
        (INF, 6.94, None),  # 10
        (-15.474, 3.11, 1.647),
        (-52.317, 6.06, 1.691),
        (-23.25, 0.5, None),
        (-96.513, 4.7, 1.67),
        (-44.524, d15, None),  # 15
        (188.7, 6.5, 1.511),
        (-86.004, d17, None),
        (-271.05, 4.0, 1.511),
        (174.2, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4406522A/example")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
# The patent leaves out the minus sign.
out["magnification_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = abs(magnification(lens))
print(json.dumps(out))
