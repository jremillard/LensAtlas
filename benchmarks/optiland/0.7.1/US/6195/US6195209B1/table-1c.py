"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1C. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 991.436  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.8149e-07, 1.119e-08, -7.1594e-11, 5.3469e-14, 1.0217e-16, -6.2815e-20),
    2: (-0.87623, 1.9588e-05, -3.3366e-08, 1.6125e-09, -7.7623e-12, -1.5088e-14, 9.8917e-17),
    13: (0.0, 1.5546e-05, 2.0202e-08, -1.6352e-10, 6.803e-13, -1.2036e-15, 8.931e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (130.7027, 3.32, 1.49174),  # 1
    (10.9287, 18.25812, None),
    (-54.7993, 1.66, 1.497),
    (78.0558, 5.395, 1.7495),
    (-39.6992, 16.00627, None),  # 5
    (INF, 16.66916, None),
    (-1557.545, 7.885, 1.497),
    (-20.3147, 1.66, 1.80518),
    (-49.6442, 0.415, None),
    (55.6114, 8.3, 1.497),  # 10
    (-34.2137, 0.415, None),
    (1158.2491, 4.98, 1.49174),
    (-43.3343, 4.88391, None),
    (INF, 30.0, 1.5168),
    (INF, 2.75, 1.45846),  # 15
    (INF, 4.35566, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-1c")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
