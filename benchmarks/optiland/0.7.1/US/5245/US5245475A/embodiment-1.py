"""Endoscope objective, 7 elements, 10 to 19.055 mm, f/4.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d8, d15
    1: (1.356, 2.979, 6.032843),
    2: (3.847, 0.488, 6.033433),
}


def rows(d5, d8, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, 0.4435, 1.51633),  # 1
        (INF, 1.3306, None),
        (6.6339, 0.5766, 1.72),
        (-6.6339, 0.4435, 1.80518),
        (INF, d5, None),  # 5
        (-3.7801, 0.6533, 1.85026),
        (-1.7534, 0.3548, 1.6968),
        (5.0275, d8, None),
        (12.6349, 1.1495, 1.61765),
        (-5.3982, 0.0887, None),  # 10
        (4.4471, 2.2177, 1.51633),
        (-4.4471, 0.3548, 1.85026),
        (14.4769, 3.024, None),
        (INF, 0.4435, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5245475A/embodiment-1")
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
print(json.dumps(out))
