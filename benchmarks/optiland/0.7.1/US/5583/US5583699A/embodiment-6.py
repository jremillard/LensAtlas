"""Zoom lens, 12 elements, 1 to 11.4 mm, f/1.66 to 1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d18, d23, d25
    1: (0.17, 5.8, 1.99, 1.02, 0.8944002),
    2: (3.48, 2.49, 1.36, 1.66, 0.8893496),
    3: (5.68, 0.29, 1.73, 1.28, 0.8926148),
}


def rows(d7, d13, d18, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (14.8459, 0.3061, 1.84666),  # 1
        (6.867, 1.1213, 1.51633),
        (25.7908, 0.0408, None),
        (14.1586, 0.5805, 1.72),
        (59.9705, 0.0408, None),  # 5
        (6.1766, 0.8523, 1.72),
        (20.3556, d7, None),
        (10.6354, 0.1633, 1.7725),
        (1.4762, 0.8341, None),
        (-4.4874, 0.1429, 1.6968),  # 10
        (3.6681, 0.1712, None),
        (3.1466, 0.4133, 1.84666),
        (17.8814, d13, None),
        (INF, 0.2449, None),
        (5.6434, 0.4931, 1.72),  # 15
        (-5.6434, 0.1199, None),
        (-3.0359, 0.2041, 1.68893),
        (-4.576, d18, None),
        (3.8997, 0.1633, 1.84666),
        (1.9223, 0.5267, 1.51633),  # 20
        (-17.5418, 0.0306, None),
        (4.2561, 0.4404, 1.48749),
        (-7.8729, d23, None),
        (INF, 1.0204, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583699A/embodiment-6")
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
