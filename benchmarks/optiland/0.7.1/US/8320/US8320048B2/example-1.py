"""Projection lens, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.0619881, -0.00785767, 0.00131173, -0.00019867, 4.81179e-06, -3.54502e-06, 2.35813e-06, -4.24493e-07, 3.30411e-08, -9.7584e-10),
    2: (-1.0, 0.0234938, 0.0120264, -0.00219444, -0.000141495, 1.06233e-05, 1.92512e-06, 8.93649e-07, -1.93273e-07, 1.41346e-08, -3.91085e-10),
    6: (0.0, 0.0, 0.00319509, 0.0, 0.017528, 0.0, -0.0122542, 0.0, 0.00302798, 0.0, 0.0),
    7: (0.0, 0.0, 0.0327452, 0.0, 0.00264792, 0.0, 0.00354601, 0.0, -0.000694095, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.865, 1.05, 1.491),  # 1
    (-6.094, 1.8, None),
    (56.155, 0.4, 1.804),
    (2.366, 5.7, None),
    (INF, 0.62, None),  # 5
    (5.826, 2.07, 1.6318),
    (7.899, 1.74, None),
    (17.845, 1.38, 1.5174),
    (-2.851, 0.1, None),
    (8.993, 0.29, 1.8467),  # 10
    (2.601, 1.73, 1.4875),
    (-4.62, 4.22, None),
    (INF, 0.31, 1.4875),
    (INF, -0.001156332, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8320048B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
