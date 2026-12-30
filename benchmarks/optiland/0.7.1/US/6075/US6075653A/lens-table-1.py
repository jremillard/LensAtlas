"""Zoom projection lens, 11 elements, 48.1 to 72 mm, f/2.3 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d13, d22
    1: (11.776, 15.949, 10.621, 17.474091),
    2: (6.186, 24.245, 7.916, 17.715171),
    3: (2.4, 33.206, 2.741, 17.337429),
}


def rows(d4, d10, d13, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (88.265, 2.0, 1.5168),  # 1
        (31.767, 15.6, None),
        (-52.063, 2.0, 1.48749),
        (90.295, d4, None),
        (92.38, 5.7, 1.7725),  # 5
        (-91.408, 0.2, None),
        (58.922, 7.9, 1.7725),
        (-44.426, 2.0, 1.84666),
        (-131.248, 0.2, None),
        (INF, d10, None),  # 10
        (-46.807, 2.0, 1.7995),
        (24.004, 6.7, 1.80518),
        (134.282, d13, None),
        (-165.57, 2.0, 1.84666),
        (46.19, 11.6, 1.48749),  # 15
        (-43.896, 4.5, None),
        (-1183.466, 6.0, 1.62299),
        (-85.67, 0.2, None),
        (66.409, 10.1, 1.62299),
        (-234.45, 0.0, None),  # 20
        (INF, 44.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075653A/lens-table-1")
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
