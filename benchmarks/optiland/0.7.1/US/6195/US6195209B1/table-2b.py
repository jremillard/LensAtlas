"""Projection lens with small lateral color for a small panel, 12 mm, F/5, table 2B. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.6  # no value depends on it
DISTANCE = 495.807  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00017194, -7.5475e-07, 2.1301e-10, 1.0133e-11, -2.75e-14, 2.1094e-17),
    2: (-0.1644, 0.00016679, 1.6614e-06, -1.7644e-08, -6.5292e-11, 4.4482e-13, 7.6509e-15),
    13: (0.0, 2.0353e-05, -6.342e-09, 4.002e-10, -1.3029e-12, -4.9655e-15, 5.6123e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-373.3806, 3.0, 1.49174),  # 1
    (13.4329, 13.61509, None),
    (-197.8296, 1.5, 1.713),
    (13.0362, 4.0, 1.80518),
    (147.1213, 10.49557, None),  # 5
    (INF, 11.11013, None),
    (330.3008, 9.0, 1.497),
    (-9.6915, 1.8, 1.8061),
    (-24.8691, 0.5, None),
    (307.3694, 8.0, 1.51742),  # 10
    (-17.8236, 0.5, None),
    (-91.4836, 4.0, 1.49174),
    (-36.8932, 2.52287, None),
    (INF, 25.4, 1.71736),
    (INF, 25.4, 1.5168),  # 15
    (INF, 1.35, 1.5168),
    (INF, -0.00123, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-2b")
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
