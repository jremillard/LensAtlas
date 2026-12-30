"""Zoom lens, 5 elements, 5.9 to 11 mm, f/3.1 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (17.97, 2.57, 0.011734),
    2: (12.99, 4.44, 0.012135),
    3: (9.17, 7.1, 0.01941),
}


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (25.081, 0.8, 1.6779),  # 1
        (7.723, d2, None),
        (INF, 1.43, None),
        (8.218, 1.66, 1.863),
        (-97.675, 1.33, None),  # 5
        (8.004, 2.85, 1.70154),
        (-3.311, 1.24, 1.80518),
        (4.248, d8, None),
        (11.215, 2.04, 1.834),
        (-89.227, 2.33, None),  # 10
        (INF, 1.0, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906868B2/embodiment-6")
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
