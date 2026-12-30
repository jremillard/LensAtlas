"""Telephoto lens, 12 elements, 300 mm, f/2.8. Optiland 0.7.1.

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
    (103.85, 19.43, 1.43387),  # 1
    (-460.24, 1.23, None),
    (97.53, 17.9, 1.497),
    (-290.78, 0.81, None),
    (-269.14, 5.63, 1.8061),  # 5
    (387.47, 10.6, None),
    (50.65, 6.14, 1.58913),
    (41.76, 24.02, None),
    (-263.32, 6.14, 1.80518),
    (-75.11, 2.56, 1.6134),  # 10
    (81.66, 29.72, None),
    (320.07, 6.14, 1.58921),
    (-61.63, 2.05, 1.816),
    (177.28, 11.07, None),
    (181.99, 3.58, 1.497),  # 15
    (-196.0, 4.87, None),
    (-45.99, 1.84, 1.76182),
    (-252.61, 10.09, None),
    (-133.98, 5.11, 1.7859),
    (-52.13, 0.1, None),  # 20
    (257.84, 4.09, 1.5927),
    (-176.36, 124.895876, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4907868A/example-6")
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
