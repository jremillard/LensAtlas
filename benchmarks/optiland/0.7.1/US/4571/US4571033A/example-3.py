"""Zoom lens, 16 elements, 36 to 131.06 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d25, d30
    1: (1.423, 27.481, 2.503, 4.962, 46.360456),
    2: (15.867, 13.037, 3.216, 18.692, 46.370424),
    3: (26.543, 2.361, 0.822, 31.763, 46.380496),
}


def rows(d5, d13, d14, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (203.976, 2.5, 1.80518),  # 1
        (67.066, 9.01, 1.6968),
        (-353.88, 0.12, None),
        (55.758, 5.53, 1.6968),
        (184.608, d5, None),  # 5
        (235.238, 1.5, 1.883),
        (23.487, 5.04, None),
        (-75.474, 1.2, 1.804),
        (47.273, 3.27, None),
        (40.714, 4.88, 1.80518),  # 10
        (-46.433, 1.86, None),
        (-34.117, 0.9, 1.79952),
        (-427.842, d13, None),
        (INF, d14, None),
        (143.647, 2.5, 1.72),  # 15
        (-220.374, 0.12, None),
        (57.016, 2.5, 1.65844),
        (123.461, 0.12, None),
        (33.272, 3.03, 1.62004),
        (75.701, 0.12, None),  # 20
        (24.716, 7.35, 1.51742),
        (-241.028, 5.57, 1.84666),
        (18.53, 5.36, None),
        (96.485, 2.68, 1.66672),
        (-54.371, d25, None),  # 25
        (-50.66, 1.4, 1.7725),
        (153.277, 2.25, 1.56965),
        (-347.01, 0.6, None),
        (141.986, 4.79, 1.6485),
        (-50.727, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4571033A/example-3")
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
