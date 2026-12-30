"""Projection lens with small lateral color for a small panel, 13 mm, F/5, table 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.65  # no value depends on it
DISTANCE = 997.65  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.224e-05, -4.1721e-07, 2.5954e-10, 6.5126e-12, -2.9931e-14, 4.4923e-17),
    2: (-0.1644, 3.0646e-05, 4.8714e-07, -8.0516e-09, -3.5004e-11, 5.8691e-13, -1.8014e-15),
    15: (0.0, 2.3562e-05, 7.3015e-09, 1.0779e-10, -5.4851e-14, -4.0961e-15, 1.9036e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-69.1029, 3.0, 1.49174),  # 1
    (12.0133, 14.95814, None),
    (52.8059, 1.5, 1.713),
    (20.8924, 4.0, 1.80518),
    (6822.6337, 10.10479, None),  # 5
    (INF, 11.17415, None),
    (-21.0369, 2.0, 1.713),
    (-48.5214, 0.0, None),
    (69.3003, 9.0, 1.497),
    (-11.6491, 1.8, 1.834),  # 10
    (-24.2392, 0.5, None),
    (81.0635, 7.0, 1.497),
    (-22.5172, 0.02752, None),
    (-161.0142, 4.0, 1.49174),
    (-38.318, 1.19361, None),  # 15
    (INF, 25.4, 1.71736),
    (INF, 25.4, 1.5168),
    (INF, 1.35, 1.5168),
    (INF, 0.00022, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-8")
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
