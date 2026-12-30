"""Miniature camera lens, 6 elements, 2.55 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 0.106, 0.1034, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.02672, -0.2048, 0.06523, -0.6922, 0.0, 0.0, 0.0),
    5: (0.0, -0.04406, -0.6568, 1.188, -1.012, 0.0, 0.0, 0.0),
    6: (0.0, -0.1898, -0.5761, 1.017, -0.3654, 0.0, 0.0, 0.0),
    7: (0.0, -0.2372, 0.2461, -0.2351, 0.1655, 0.0, 0.0, 0.0),
    8: (0.0, 0.06785, 0.05892, -0.1329, 0.04258, 0.0, 0.0, 0.0),
    9: (0.0, 0.213, -0.1065, -0.124, 0.1684, -0.09393, 0.02759, -0.003419),
    10: (0.0, -0.2697, 0.1788, -0.273, 0.3048, -0.1842, 0.05848, -0.007848),
    11: (0.0, -0.05522, -0.1344, 0.1143, -0.03301, -0.006984, 0.005112, -0.0006594),
    12: (0.0, 0.003781, -0.05498, 0.06225, -0.02251, -0.002898, 0.002889, -0.0003905),
    13: (0.0, -0.2044, 0.06994, -0.01564, 0.001283, -0.0005497, 0.0002844, -4.317e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.0, 0.277, 1.5371),  # 1
    (3.048, 0.47, None),
    (INF, 0.0, None),
    (7.066, 0.542, 1.5371),
    (-1.91, 0.113, None),  # 5
    (-21.273, 0.557, 1.5371),
    (-1.514, 0.028, None),
    (5.988, 0.249, 1.6689),
    (2.805, 0.563, None),
    (2.062, 0.249, 1.5371),  # 10
    (1.953, 0.302, None),
    (36.355, 0.249, 1.6689),
    (2.041, 0.16, None),
    (INF, 0.21, 1.5187),
    (INF, 0.452, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11442247B2/table-11")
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
