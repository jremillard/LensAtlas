"""Projection lens for a television tube, 89.894 mm, six lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.882964, -5.842e-08, -4.0007e-10, 6.434e-14, -4.381e-19),
    2: (3.331045, -6.086e-08, -4.104e-10, 1.274e-13, -1.052e-17),
    4: (-99.142385, 1.126e-07, 1.21e-10, 1.978e-14, -2.791e-18),
    5: (-2.29465, 4.261e-08, -3.628e-11, -5.793e-15, -2.079e-18),
    9: (-162.951939, -1.796e-08, 5.04e-11, -9.532e-14, 7.232e-17),
    10: (8.798351, 1.002e-06, 6.651e-11, 8.984e-14, 3.255e-18),
    11: (0.391387, -3.605e-07, -2e-10, 5.406e-13, -1.133e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (79.40808, 8.0, 1.4915),  # 1
    (106.54364, 30.764695, None),
    (INF, 0.0, None),
    (-325.94296, 7.251958, 1.4915),
    (-220.18334, 0.41565, None),  # 5
    (70.38548, 23.002122, 1.58913),
    (-112.57873, 4.0, 1.7552),
    (-264.6104, 14.595114, None),
    (665.72211, 8.0, 1.4915),
    (-290.20531, 32.470461, None),  # 10
    (-50.0, 3.5, 1.5),
    (-52.0, 9.0, 1.4392),
    (INF, 14.1, 1.5399),
    (-350.0, -0.35, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633757A/table-10")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
