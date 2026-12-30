"""Zoom lens, 9 elements, 5.97 to 16.89 mm, f/2.62 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (19.29, 3.69, 4.287, 1.000339),
    2: (7.51, 8.58, 4.703, 1.000283),
    3: (1.5, 19.167, 3.046, 1.000201),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000350415, -7.96879e-06, 4.2696e-07, -2.31083e-08, 4.71718e-10, -5.88042e-13, -1.34984e-13, 1.38887e-15),
    8: (0.0, -5.40074e-05, 2.68871e-07, -4.69765e-08, 1.63234e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 4.35436e-06, -2.32623e-06, 1.07805e-07, -1.44986e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -4.43447e-05, 6.39748e-06, -2.821e-07, 4.82472e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (71.467, 1.2, 1.7725),  # 1
        (10.166, 1.29, None),
        (17.614, 1.2, 1.8061),
        (7.308, 3.72, None),
        (17.607, 2.4, 1.76182),  # 5
        (INF, d6, None),
        (INF, 1.0, None),
        (22.999, 1.64, 1.6935),
        (-70.369, 0.1, None),
        (6.647, 2.27, 1.80518),  # 10
        (4.284, 3.01, 1.48749),
        (217.982, 0.8, 1.8061),
        (6.876, 0.48, None),
        (22.531, 2.24, 1.48749),
        (-12.617, d15, None),  # 15
        (15.63, 2.09, 1.48749),
        (-9260.106, d17, None),
        (INF, 1.98, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829102B2/embodiment-13")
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
