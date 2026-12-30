"""Endoscope objective, 7 elements, 10 to 18.914 mm, f/4.91. Optiland 0.7.1.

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

POSITIONS = {  # d5, d8, d13, d15
    1: (2.118, 3.53, 0.847, 6.24086),
    2: (3.232, 0.487, 2.776, 6.24301),
}


def rows(d5, d8, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (INF, 0.4426, 1.51633),  # 1
        (INF, 1.3719, None),
        (6.208, 0.593, 1.72),
        (-6.208, 0.354, 1.80518),
        (276.9352, d5, None),  # 5
        (-4.4263, 0.6519, 1.85026),
        (-1.8721, 0.354, 1.6968),
        (4.4745, d8, None),
        (8.0397, 1.2082, 1.61765),
        (-6.2215, 0.0885, None),  # 10
        (4.0919, 2.1154, 1.51633),
        (-4.0919, 0.354, 1.85026),
        (8.8045, d13, None),
        (INF, 0.4426, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5245475A/embodiment-3")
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
