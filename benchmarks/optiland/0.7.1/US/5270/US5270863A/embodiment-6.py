"""Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.428, 3.177, 7.494, 1.159618),
    2: (6.195, 5.993, 9.911, 1.159537),
    3: (1.0, 5.757, 15.372, 1.159719),
}


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (75.7823, 1.0, 1.7725),  # 1
        (7.8134, 3.1161, None),
        (9.1395, 1.9, 1.80518),
        (11.788, d4, None),
        (INF, 1.0, None),  # 5
        (20.2183, 1.6, 1.7725),
        (-23.4407, 0.2, None),
        (9.0615, 2.0513, 1.7725),
        (59.6821, 0.5, None),
        (-52.6111, 3.7641, 1.80518),  # 10
        (5.7398, d11, None),
        (17.5525, 2.3, 1.51633),
        (-16.786, d13, None),
        (INF, 0.6, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270863A/embodiment-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
