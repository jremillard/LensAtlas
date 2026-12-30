"""Mask projection lens 1:1, 173 mm, for alignment. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 173.5473  # of the object

ROWS = [  # radius, thickness, index
    (-797.301, 5.0, 1.60342),  # 1
    (146.811, 5.928, None),
    (138.701, 13.0, 1.6779),
    (-253.719, 0.12, None),
    (295.785, 9.0, 1.6779),  # 5
    (-1048.386, 0.12, None),
    (106.192, 18.0, 1.6779),
    (384.833, 0.12, None),
    (80.414, 20.335, 1.51633),
    (-145.31, 11.764, 1.6393),  # 10
    (45.879, 15.855, None),
    (-337.179, 2.0, 1.6398),
    (87.582, 6.0, 1.6485),
    (-87.582, 2.0, 1.6398),
    (337.179, 15.855, None),  # 15
    (-45.879, 11.764, 1.6393),
    (145.31, 20.335, 1.51633),
    (-80.414, 0.12, None),
    (-384.833, 18.0, 1.6779),
    (-106.192, 0.12, None),  # 20
    (1048.386, 9.0, 1.6779),
    (-295.785, 0.12, None),
    (253.719, 13.0, 1.6779),
    (-138.701, 5.928, None),
    (-146.811, 5.0, 1.60342),  # 25
    (797.301, 173.5473, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("USRE29856E/alignment")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
