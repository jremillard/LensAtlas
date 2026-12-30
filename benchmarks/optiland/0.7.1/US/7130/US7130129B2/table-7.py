"""Relay lens for a lithography mask, 248 nm, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2483  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 44.12  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (1.1741, 3.9084e-08, 3.863e-13, 6.5586e-17, -3.3899e-21, 1.2432e-25),
    12: (0.2501, -2.187e-08, 5.4913e-14, -7.7358e-17, 4.1956e-21, -1.2014e-25),
    17: (-0.2356, -3.4023e-08, -1.0405e-12, 7.3414e-17, -9.7841e-21, 3.0608e-25),
    22: (0.8321, 1.435e-07, -4.9565e-12, 5.753e-16, -3.6123e-20, 1.5494e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-42.28, 30.35, 1.508379),  # 1
    (-78.14, 0.9, None),
    (-338.66, 37.3, 1.508379),
    (-124.59, 0.86, None),
    (2979.91, 45.5, 1.508379),  # 5
    (-219.18, 1.65, None),
    (5302.65, 40.0, 1.508379),
    (-230.16, 156.3, None),
    (-377.28, 26.0, 1.508379),
    (-224.2, 40.6, None),  # 10
    (INF, 6.0, None),
    (212.83, 39.7, 1.508379),
    (1296.09, 120.3, None),
    (523.3, 11.7, 1.508379),
    (128.28, 148.73, None),  # 15
    (INF, 113.55, None),
    (146.29, 33.9, 1.508379),
    (345.28, 94.3, None),
    (-268.89, 55.0, 1.508379),
    (-200.89, 0.8, None),  # 20
    (1616.33, 35.5, 1.508379),
    (-174.93, 2.2, None),
    (256.46, 15.9, 1.508379),
    (96.08, 96.71, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7130129B2/table-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
