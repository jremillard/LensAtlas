"""Camera lens, 5 elements, 16.8176 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.029, -0.000724, -1.089e-05, -5.696e-07, 2.501e-08, -1.278e-10),
    2: (-0.178, -0.001063, -1.898e-05, -1.086e-06, 6.874e-08, -1.543e-09),
    9: (11.038, -0.001008, -5.391e-06, 2.114e-07, -3.314e-08, 1.342e-09),
    10: (16.782, -0.00116, 3.797e-05, -2.725e-06, 1.164e-07, -1.727e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.3163, 1.9906, 1.59),  # 1
    (5.6801, 1.6726, None),
    (INF, 3.1925, None),
    (-36.9238, 3.976, 1.62),
    (-10.8569, 0.1, None),  # 5
    (8.6798, 3.9462, 1.62),
    (-31.8962, 4.1326, 1.73),
    (10.0854, 2.5036, None),
    (-49.571, 3.4796, 1.65),
    (-71.2155, 1.246, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 2.0724, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-17")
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
