"""Zoom lens, 14 elements, 1 to 5.7 mm, f/2 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.11, 2.0, 0.2, 0.8714065),
    2: (1.42, 0.42, 0.47, 0.8727929),
    3: (1.94, 0.25, 0.12, 0.8694292),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (6.766, 0.131, 1.80518),  # 1
        (2.968, 0.585, 1.51633),
        (-6.02, 0.02, None),
        (2.336, 0.282, 1.60311),
        (5.996, d5, None),  # 5
        (8.529, 0.08, 1.6968),
        (1.095, 0.272, None),
        (-1.317, 0.07, 1.6968),
        (1.317, 0.252, 1.84666),
        (57.505, d10, None),  # 10
        (-2.356, 0.08, 1.6968),
        (-35.687, d12, None),
        (6.517, 0.272, 1.71299),
        (-2.233, 0.333, None),
        (INF, 0.182, None),  # 15
        (3.944, 0.242, 1.62299),
        (-5.33, 0.118, None),
        (-1.62, 0.09, 1.80518),
        (-12.394, 0.015, None),
        (4.276, 0.262, 1.67003),  # 20
        (-2.993, 1.338, None),
        (1.825, 0.07, 1.80518),
        (1.201, 0.072, None),
        (2.19, 0.242, 1.65844),
        (-4.004, 0.505, None),  # 25
        (INF, 0.606, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5056900A/example-5")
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
