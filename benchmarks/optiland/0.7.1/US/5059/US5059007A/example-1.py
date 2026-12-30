"""Zoom lens, 16 elements, 82 to 195 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d18, d30
    1: (17.096, 25.236, 21.2, 39.820084),
    2: (46.34, 14.112, 3.079, 39.81892),
    3: (60.828, 0.994, 1.709, 39.81611),
}


def rows(d10, d15, d18, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (109.98, 3.0, 1.80518),  # 1
        (71.06, 0.2, None),
        (70.91, 11.3, 1.497),
        (-368.46, 0.15, None),
        (89.27, 6.8, 1.497),  # 5
        (970.58, 1.824, None),
        (875.81, 3.8, 1.84666),
        (-273.99, 0.1, None),
        (-273.46, 2.0, 1.72),
        (155.59, d10, None),  # 10
        (-220.25, 1.4, 1.7725),
        (48.23, 5.25, None),
        (-51.24, 1.4, 1.60311),
        (56.34, 4.3, 1.84666),
        (-831.14, d15, None),  # 15
        (153.99, 7.3, 1.497),
        (-34.05, 1.4, 1.834),
        (-52.24, d18, None),
        (56.29, 5.21, 1.804),
        (247.68, 6.32, None),  # 20
        (53.03, 3.3, 1.804),
        (120.88, 4.15, None),
        (-934.2, 4.04, 1.80518),
        (45.07, 21.55, None),
        (173.63, 4.89, 1.6223),  # 25
        (-68.04, 17.28, None),
        (-38.44, 3.01, 1.7859),
        (-112.76, 5.02, None),
        (68.54, 3.8, 1.72),
        (338.6, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5059007A/example-1")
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
