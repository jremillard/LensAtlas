"""Infrared lens with one glass and four plastic lenses, 5 elements, 4.35 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.55824, -0.0092834, -0.00090986, 6.4154e-05, -3.9624e-06, -1.0785e-07, 2.0235e-08, -3.1521e-09),
    2: (-0.78883, 0.00075723, 4.399e-05, -0.00059174, 0.00045262, -6.251e-05, -5.3664e-06, 2.4525e-06),
    4: (5.0117, 0.0011268, -0.01561, 0.016454, -0.011033, 0.0038599, -0.00066538, 3.7018e-05),
    5: (-0.68544, 0.044654, -0.024191, 0.009684, -0.0028098, 0.0003609, 1.6336e-05, -8.31e-06),
    6: (32.919, -0.012536, -0.0033253, 0.0035342, -0.0019882, 0.00058915, -8.8271e-05, 4.7717e-06),
    7: (-3.743, -0.030277, 0.018064, -0.0061945, 0.00078379, 0.00021886, -8.4886e-05, 8.0818e-06),
    10: (44.191, -0.037034, 0.0035902, -0.0003619, 0.00011134, 2.8361e-06, -3.5154e-06, 2.0937e-07),
    11: (7.9456, -0.024001, 0.0043152, -0.00017107, -3.8276e-05, 2.2343e-05, -4.2263e-06, 2.5103e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.213, 0.735, 1.5275),  # 1
    (1.22, 3.176, None),
    (INF, -0.062, None),
    (5.198, 1.472, 1.5275),
    (-2.312, 0.151, None),  # 5
    (11.671, 0.887, 1.6227),
    (1.965, 0.35, None),
    (7.05, 1.687, 1.7187),
    (-4.152, 0.04, None),
    (-19.718, 0.61, 1.6227),  # 10
    (14.493, 0.873, None),
    (INF, 0.7, 1.51),
    (INF, 2.35, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733489B2/embodiment-2")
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
