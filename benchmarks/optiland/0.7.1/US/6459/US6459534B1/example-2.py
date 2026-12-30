"""Lithography lens for 193 nm, NA 0.65, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 78.337  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.73623e-08, 1.038222e-12, -3.965564e-16, -5.505777e-21, 3.907528e-24, -2.229541e-28),
    7: (0.0, 4.848022e-09, 4.158133e-12, 1.071518e-16, -9.26675e-21, 7.709364e-25, -4.176635e-29),
    12: (0.0, -1.028517e-07, 1.142371e-11, 1.548505e-15, 3.030974e-19, -8.699782e-24, 1.590852e-26),
    20: (0.0, 2.096099e-08, 3.467669e-13, 2.256954e-18, -4.666722e-23, -1.19079e-27, 8.053524e-32),
    24: (0.0, -3.621224e-09, -5.579396e-13, 7.419379e-18, -3.142413e-22, 7.943315e-27, -9.396981e-32),
    26: (0.0, -2.374654e-08, 3.14142e-13, -2.583907e-18, 8.955907e-23, -8.404456e-27, 7.322317e-32),
    34: (0.0, 6.812835e-08, 5.847001e-12, -1.362069e-17, 8.105142e-20, -1.014027e-23, 8.198208e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 11.0, 1.5602),  # 1
    (291.96, 13.576, None),
    (-2468.391, 18.43, 1.5602),
    (-212.937, 2.174, None),
    (632.275, 36.661, 1.5602),  # 5
    (-195.51, 1.716, None),
    (209.897, 30.803, 1.5602),
    (INF, 10.964, None),
    (179.37, 11.379, 1.5602),
    (85.411, 36.359, None),  # 10
    (INF, 9.31, 1.5602),
    (137.526, 70.188, None),
    (-94.815, 9.31, 1.5602),
    (354.874, 22.479, None),
    (-94.483, 10.344, 1.5602),  # 15
    (-819.857, 20.429, None),
    (-1867.588, 33.299, 1.5602),
    (-217.001, 1.0, None),
    (INF, 40.0, 1.5602),
    (-234.059, 1.0, None),  # 20
    (477.242, 37.938, 1.5602),
    (-515.192, 86.709, None),
    (INF, 120.402, None),
    (298.27, 48.2, 1.5602),
    (INF, 11.574, None),  # 25
    (275.687, 36.978, 1.5602),
    (INF, 10.799, None),
    (203.097, 32.137, 1.5602),
    (533.727, 2.293, None),
    (186.253, 28.417, 1.5602),  # 30
    (1013.907, 5.512, None),
    (1325.581, 18.749, 1.5602),
    (107.474, 22.379, None),
    (180.126, 18.257, 1.5602),
    (INF, 50.898, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6459534B1/example-2")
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
