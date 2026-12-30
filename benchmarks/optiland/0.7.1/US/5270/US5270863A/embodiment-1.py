"""Zoom lens, 5 elements, 10 to 16 mm, f/4.5 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d8, d10, d12
    1: (7.825, 2.893, 4.166, 1.143571),
    2: (5.119, 4.508, 5.256, 1.143099),
    3: (2.043, 5.136, 7.734, 1.14247),
}


def rows(d2, d8, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-21.6988, 1.0, 1.72916),  # 1
        (24.6193, d2, None),
        (INF, 0.2, None),
        (18.9362, 1.6, 1.79952),
        (-15.4573, 0.2, None),  # 5
        (6.2535, 2.0241, 1.57309),
        (-13.5326, 3.6175, 1.80518),
        (4.4917, d8, None),
        (16.4934, 2.8, 1.48749),
        (-8.7881, d10, None),  # 10
        (INF, 0.6, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270863A/embodiment-1")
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
