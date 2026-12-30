"""Wide-angle lens, 4 elements, 2.41 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.769079, 0.00270705, -0.000160653, 5.37853e-06, -8.15435e-08),
    4: (-1.71633, 0.00640322, -0.000166872, 8.18927e-06, -8.16843e-09),
    6: (-0.839844, -0.000185333, 8.59034e-06, -5.56907e-08, 0.0),
    7: (7.31789, -0.000446747, 3.81024e-05, -3.80322e-07, 0.0),
    8: (-3.70256, -0.000759605, 4.68472e-06, 3.51524e-07, -4.72965e-09),
    9: (1.20079, 0.000628101, -1.38486e-05, 7.14766e-07, 5.23355e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.469, 0.8, 1.9109),  # 1
    (5.295, 2.6887, None),
    (17.5, 0.9756, 1.535),
    (4.389, 7.9059, None),
    (INF, 0.7189, None),  # 5
    (8.442, 2.5904, 1.535),
    (-16.684, 2.0205, None),
    (9.468, 2.5, 1.535),
    (-10.381, 2.5, None),
    (INF, 0.3, 1.5163),  # 10
    (INF, 2.0, None),
    (INF, 0.5, 1.5163),
    (INF, 1.8, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11402609B2/table-8")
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
