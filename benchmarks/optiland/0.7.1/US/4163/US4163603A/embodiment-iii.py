"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (379.592, 17.14, 1.65844),  # 1
    (2022.604, 0.82, None),
    (203.363, 17.96, 1.713),
    (60.163, 13.67, None),
    (123.061, 5.31, 1.6968),  # 5
    (62.286, 15.1, None),
    (247.755, 26.94, 1.65844),
    (-2564.49, 0.41, None),
    (157.673, 4.49, 1.6968),
    (93.878, 8.98, None),  # 10
    (125.616, 31.43, 1.7495),
    (-934.694, 10.82, None),
    (-1846.653, 16.33, 1.56384),
    (-92.653, 19.18, None),
    (-115.51, 9.8, 1.74443),  # 15
    (-102.041, 3.27, 1.80518),
    (225.576, 5.71, None),
    (-696.873, 13.88, 1.74443),
    (-92.347, 0.41, None),
    (612.245, 15.1, 1.6968),  # 20
    (-193.061, 156.464692, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4163603A/embodiment-iii")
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
