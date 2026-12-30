"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1B. Optiland 0.7.1.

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
DISTANCE = 990.865  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.6176e-07, 1.0942e-08, -7.078e-11, 5.5932e-14, 1.0626e-16, -5.0397e-20),
    2: (-0.87623, 2.2483e-05, -2.991e-08, 1.5696e-09, -7.5487e-12, -1.3617e-14, 1.0615e-16),
    13: (0.0, 1.5668e-05, 2.0198e-08, -1.4769e-10, 6.7756e-13, -1.4567e-15, 1.7726e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (103.609, 3.32, 1.49174),  # 1
    (11.1107, 18.27333, None),
    (-46.8988, 1.66, 1.497),
    (72.0284, 5.395, 1.7495),
    (-39.0089, 16.24558, None),  # 5
    (INF, 16.96362, None),
    (INF, 7.885, 1.48749),
    (-17.2589, 1.66, 1.80518),
    (-46.1508, 0.415, None),
    (67.5491, 8.3, 1.58913),  # 10
    (-32.1168, 0.415, None),
    (-332.0, 4.98, 1.49174),
    (-43.6995, 5.00249, None),
    (INF, 30.0, 1.5168),
    (INF, 2.75, 1.45846),  # 15
    (INF, 4.36043, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-1b")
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
