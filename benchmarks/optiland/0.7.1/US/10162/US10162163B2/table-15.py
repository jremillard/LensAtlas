"""Reproduction lens for a close object, 12 elements, 55.37 mm, magnification 0.2, NA 0.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 30.1268  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.31309e-05, 0.0, 0.0),
    7: (0.0, 1.4805e-06, 0.0, 0.0),
    8: (0.0, 4.25733e-06, 0.0, 0.0),
    12: (0.0, -9.21321e-07, 3.53938e-08, 0.0),
    13: (-0.493, -3.79073e-06, -3.10354e-07, 0.0),
    17: (0.0, 4.16918e-05, -6.83531e-08, 0.0),
    18: (0.0, 2.16273e-06, -4.8936e-08, 0.0),
    21: (0.0, 1.1481e-05, 0.0, 0.0),
    22: (0.0, 0.000128351, 4.95827e-07, 0.0),
    23: (0.0, -0.000265185, 4.28039e-07, 0.0),
    24: (0.0, -0.000382953, 1.01724e-06, -5.17604e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (233.107, 17.36, 1.91082),  # 1
    (-211.459, 29.43, None),
    (77.946, 11.83, 1.91082),
    (164.873, 21.87, None),
    (52.979, 4.27, 1.53366),  # 5
    (12.181, 5.28, None),
    (-101.652, 4.45, 1.53366),
    (-48.773, 2.58, None),
    (18.213, 1.5, 1.7152),
    (10.655, 7.55, None),  # 10
    (INF, -0.03, None),
    (44.133, 3.17, 1.53366),
    (-13.343, 0.4, None),
    (-15.701, 1.5, 1.72066),
    (95.296, 3.31, 1.618),  # 15
    (-17.999, 2.9, None),
    (24.221, 4.38, 1.497),
    (259.803, 4.14, None),
    (16.111, 3.02, 1.59551),
    (24.765, 3.7, None),  # 20
    (-28.27, 3.66, 1.53366),
    (-30.0, 5.42, None),
    (27.481, 5.0, 1.53366),
    (12.238, 3.0, None),
    (INF, 0.3, 1.51633),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-15")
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
