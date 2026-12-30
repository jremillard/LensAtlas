"""Zoom lens, 14 elements, 22.75 to 155.4 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d21, d27
    1: (1.3, 15.155, 4.193, 33.00166),
    2: (20.632, 7.948, 0.937, 49.13274),
    3: (33.92, 1.2, 0.7, 62.6975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 4.4355027e-06, 3.7073814e-08, -1.429896e-09, 1.3373838e-11, -4.1256179e-14),
    21: (0.0, 1.0880422e-05, 8.7297423e-08, -4.620411e-10, -1.6402917e-11, 3.0793032e-13),
    24: (0.0, -6.9215309e-06, -1.8251333e-06, 6.5109565e-08, -1.6403658e-09, 1.5287778e-11),
    25: (0.0, 6.9987925e-05, -1.5500116e-06, 5.3872257e-08, -1.2642621e-09, 1.1335431e-11),
}  # fmt: skip


def rows(d6, d14, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (73.644, 0.85, 1.8335),  # 1
        (49.348, 0.01, 1.514),
        (49.348, 6.787, 1.60311),
        (-712.296, 0.1, None),
        (35.459, 3.967, 1.4931),  # 5
        (74.524, d6, None),
        (46.57, 0.85, 1.76743),
        (10.755, 4.53, None),
        (-27.774, 0.85, 1.7545),
        (46.989, 0.1, None),  # 10
        (24.01, 2.281, 1.8335),
        (-90.639, 2.743, None),
        (-17.051, 0.85, 1.7545),
        (-43.623, d14, None),
        (INF, 0.1, None),  # 15
        (21.24, 3.209, 1.51823),
        (-44.629, 0.891, None),
        (23.33, 4.839, 1.48749),
        (-36.872, 1.199, None),
        (-20.796, 0.85, 1.84666),  # 20
        (270.86, d21, None),
        (23.066, 3.862, 1.51742),
        (-18.159, 1.524, None),
        (-35.189, 0.85, 1.76743),
        (26.402, 3.487, None),  # 25
        (48.817, 1.623, 1.67339),
        (-167.772, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081385A/embodiment-6")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
