"""Telephoto lens, 5 elements, 248.9 mm, f/5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (103.91, 5.09, 1.62299),  # 1
    (-4803.53, 0.19, None),
    (54.77, 8.51, 1.497),
    (-514.24, 9.38, None),
    (-215.3, 2.1, 1.51742),  # 5
    (96.44, 7.98, None),
    (228.79, 1.8, 1.64769),
    (47.07, 21.21, None),
    (INF, 1.6, 1.51633),
    (INF, 3.3, 1.4165),  # 10
    (INF, 1.6, 1.51633),
    (INF, 20.0, None),
    (INF, 122.0, 1.56883),
    (INF, 38.37, None),
    (70.38, 4.0, 1.70154),  # 15
    (240.7, 20.879843, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5661597A/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
