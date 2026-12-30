"""Projection lens, 5 elements, 7.8 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00058389, -3.4706e-05, 5.8161e-07, -5.3789e-09),
    2: (0.0, -4.967e-05, -7.8966e-05, 3.5963e-07, -2.2732e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.291, 0.8, 1.8061),  # 1
    (4.399, 4.706, None),
    (12.074, 1.66, 1.8),
    (-35.988, 4.188, None),
    (INF, 5.366, None),  # 5
    (-35.656, 0.6, 1.8467),
    (8.863, 3.512, 1.4875),
    (-9.287, 1.049, None),
    (16.769, 3.107, 1.804),
    (-29.533, 3.219, None),  # 10
    (INF, 13.6, 1.5163),
    (INF, -0.001505347, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-7")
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
