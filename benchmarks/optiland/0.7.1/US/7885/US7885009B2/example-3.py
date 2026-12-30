"""Projection lens, 4 elements, 9.9 mm, f/2.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00015704, -2.031e-05, 6.7153e-07, -6.0498e-09),
    10: (0.0, -8.9793e-05, -2.0432e-05, 5.4839e-07, -4.3011e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (55.056, 1.46, 1.8467),  # 1
    (-35.362, 0.9, None),
    (INF, 2.82, None),
    (INF, 2.09, None),
    (-4.332, 0.6, 1.8467),  # 5
    (68.788, 0.39, None),
    (-19.133, 2.97, 1.7725),
    (-5.213, 0.1, None),
    (14.091, 3.21, 1.6935),
    (-18.318, 1.71, None),  # 10
    (INF, 12.0, 1.7725),
    (INF, 2.1, 1.5163),
    (INF, -0.003892816, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-3")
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
