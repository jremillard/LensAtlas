"""Reproduction lens for a close object, 13 elements, 11.7 mm, magnification 0.85, NA 0.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.59  # no value depends on it
DISTANCE = 18.1165  # of the object

ASPHERES = {  # surface: K, A4
    2: (-1.232, 0.0),
    3: (0.0, 3.85355e-06),
    4: (0.0, -5.02295e-06),
    5: (-3.224, -2.82481e-05),
    8: (-1.801, 7.66872e-07),
    16: (-0.579, 1.13991e-06),
    17: (0.0, 2.37246e-06),
    18: (0.0, 1.24827e-05),
    19: (0.0, -8.252e-06),
    20: (-2.866, 0.000179188),
    21: (0.0, 5.51534e-06),
    22: (0.0, 3.73931e-06),
    23: (0.0, -1.36482e-06),
    24: (0.0, 5.28357e-06),
    25: (0.0, -3.99482e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (200.0, 4.44, 1.78069),  # 1
    (-16.891, 2.71, None),
    (-16.322, 3.3, 1.64216),
    (22.199, 2.69, None),
    (24.152, 4.5, 1.497),  # 5
    (-21.05, 0.1, None),
    (19.474, 4.83, 1.497),
    (-21.043, 0.1, None),
    (8.264, 3.16, 1.6177),
    (31.355, 0.7, 1.72047),  # 10
    (5.948, 1.85, None),
    (INF, 0.7, None),
    (-18.538, 0.7, 1.72047),
    (8.011, 1.71, 1.618),
    (19.989, 0.79, None),  # 15
    (14.32, 3.99, 1.497),
    (-16.644, 0.1, None),
    (15.0, 2.47, 1.497),
    (19.201, 3.2, None),
    (12.099, 3.93, 1.6349),  # 20
    (-38.092, 1.78, None),
    (-19.577, 0.7, 1.53368),
    (105.748, 1.78, None),
    (-11.682, 1.0, 1.53368),
    (32.477, 1.04, None),  # 25
    (INF, 0.38, 1.5164),
    (INF, 1.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-16")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
print(json.dumps(out))
