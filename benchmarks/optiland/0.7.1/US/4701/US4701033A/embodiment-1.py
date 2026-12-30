"""Zoom lens, 10 elements, 39 to 62 mm, f/3.6 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d16, d18
    1: (2.0, 5.87, 15.158, 7.263034),
    2: (7.109, 4.265, 8.813, 15.212537),
    3: (13.059, 3.0, 3.028, 22.26227),
}


def rows(d5, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (57.985, 1.5, 1.84666),  # 1
        (29.417, 3.3, 1.6968),
        (76.987, 0.15, None),
        (20.517, 3.7, 1.6968),
        (45.102, d5, None),  # 5
        (-46.081, 1.1, 1.7425),
        (18.868, 1.7, 1.80518),
        (43.67, d8, None),
        (48.677, 1.708, 1.7725),
        (-54.163, 0.15, None),  # 10
        (20.458, 1.815, 1.713),
        (122.565, 0.36, None),
        (-84.395, 1.603, 1.80518),
        (23.349, 2.523, None),
        (57.734, 2.576, 1.66446),  # 15
        (-37.964, d16, None),
        (-18.162, 2.5, 1.6968),
        (-69.675, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4701033A/embodiment-1")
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
