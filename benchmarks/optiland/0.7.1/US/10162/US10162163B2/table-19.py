"""Reproduction lens for a close object, 12 elements, 12.21 mm, magnification 0.8, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.61  # no value depends on it
DISTANCE = 30.0932  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-2.501, 3.96328e-07, 0.0, 0.0),
    14: (0.0, 7.37862e-05, 0.0, 0.0),
    15: (-0.579, 9.90599e-05, 0.0, 0.0),
    16: (0.0, 6.45169e-05, 0.0, 0.0),
    19: (0.0, -1.65312e-07, -3.31238e-08, 0.0),
    20: (0.0, 6.33148e-08, 1.47372e-06, 0.0),
    21: (0.0, 2.52692e-08, 1.69426e-06, 2.53564e-08),
    22: (0.0, 9.53833e-09, -7.46227e-07, 1.01372e-07),
    23: (0.0, -0.00169115, 9.17126e-05, -1.39048e-06),
    24: (0.0, -0.00171866, 6.91391e-05, -8.66396e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.174, 2.53, 1.7552),  # 1
    (181.093, 4.69, None),
    (80.0, 2.74, 1.7552),
    (-222.051, 5.36, None),
    (-19.728, 1.01, 1.6398),  # 5
    (55.506, 0.1, None),
    (18.713, 4.22, 1.497),
    (-20.481, 1.82, None),
    (14.895, 2.67, 1.717),
    (-170.914, 0.71, 1.69895),  # 10
    (37.736, 0.8, None),
    (INF, 0.78, None),
    (-32.704, 0.7, 1.68893),
    (10.611, 0.1, None),
    (9.944, 7.91, 1.497),  # 15
    (-23.726, 0.3, None),
    (INF, 15.0, 1.84666),
    (INF, 0.34, None),
    (14.537, 3.07, 1.76182),
    (-22.336, 0.43, None),  # 20
    (-39.9, 0.76, 1.53368),
    (10.795, 3.75, None),
    (-8.659, 0.86, 1.53368),
    (34.534, 1.04, None),
    (INF, 0.3, 1.5164),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-19")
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
radius, thickness, index = ROWS[20]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
print(json.dumps(out))
