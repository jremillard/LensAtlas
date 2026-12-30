"""Projection lens, 8 elements, 7.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (-1.0, 7.2078e-05, 0.0023139, -0.0010333, 0.00016107, 5.5693e-06, -1.1862e-06, 1.5435e-06, 2.6429e-07, -1.878e-07, -9.9748e-08, 2.7997e-09, 1.4969e-08, -2.2535e-09),
    4: (-1.0, -0.0013696, 0.0039854, -0.0017348, -0.0002676, 0.00027567, 4.4089e-05, -2.2054e-05, -9.7358e-06, 6.5086e-07, 1.0996e-06, 6.8375e-08, -9.6556e-08, 1.0113e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.229, 0.8, 1.74),  # 1
    (4.45, 1.46, None),
    (7.8, 2.0, 1.491),
    (6.619, 1.57, None),
    (14.081, 5.5, 1.7847),  # 5
    (-12.532, 2.15, None),
    (INF, 2.67, None),
    (-17.214, 0.8, 1.8061),
    (13.525, 2.0, None),
    (40.568, 3.0, 1.7292),  # 10
    (-9.52, 1.35, None),
    (27.766, 0.8, 1.8467),
    (9.839, 3.0, 1.497),
    (-25.445, 0.1, None),
    (14.426, 2.0, 1.4875),  # 15
    (301.906, 3.4, None),
    (INF, 11.5, 1.9037),
    (INF, 2.1, 1.5163),
    (INF, 0.00373601, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-26")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
