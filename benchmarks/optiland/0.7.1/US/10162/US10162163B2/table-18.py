"""Reproduction lens for a close object, 11 elements, 12.64 mm, magnification 0.7, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.63  # no value depends on it
DISTANCE = 30.1182  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-3.192, 7.1392e-07, 0.0, 0.0),
    14: (0.0, 3.25419e-05, 0.0, 0.0),
    15: (-0.579, 5.93467e-05, 0.0, 0.0),
    16: (0.0, 6.72038e-05, 0.0, 0.0),
    19: (0.0, 1.76259e-08, -4.17456e-07, 0.0),
    20: (0.0, 1.01402e-08, 1.04686e-06, 0.0),
    21: (0.0, 8.27455e-08, 3.38041e-06, 8.33125e-09),
    22: (0.0, 1.41816e-08, -1.86899e-06, 1.0651e-07),
    23: (0.0, -0.00206017, 0.000113032, -1.71376e-06),
    24: (0.0, -0.00217095, 8.98014e-05, -1.1536e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.415, 3.82, 1.7552),  # 1
    (2027.159, 7.82, None),
    (77.031, 4.29, 1.7552),
    (-284.348, 2.68, None),
    (-20.023, 1.45, 1.6398),  # 5
    (56.991, 0.1, None),
    (17.913, 4.7, 1.497),
    (-21.946, 1.7, None),
    (14.738, 2.69, 1.717),
    (-281.995, 0.73, 1.69895),  # 10
    (36.28, 0.82, None),
    (INF, 0.8, None),
    (-34.654, 0.7, 1.68893),
    (10.551, 0.1, None),
    (9.913, 4.39, 1.497),  # 15
    (-23.929, 0.1, None),
    (INF, 15.0, 1.84666),
    (INF, 0.13, None),
    (13.672, 3.04, 1.76182),
    (-24.009, 0.44, None),  # 20
    (-49.111, 0.76, 1.53368),
    (10.855, 3.72, None),
    (-7.526, 0.71, 1.53368),
    (53.957, 1.01, None),
    (INF, 0.3, 1.5164),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-18")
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
radius, thickness, index = ROWS[18]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
radius, thickness, index = ROWS[20]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
print(json.dumps(out))
