"""Zoom lens, 6 elements, 28.5 to 88.5 mm, f/4.1 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (13.3, 14.232, 8.20832),
    2: (5.9, 7.365, 28.85973),
    3: (2.0, 2.2, 66.04097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00029078, 3.5785e-06, -2.1912e-08, 7.5087e-11, -1.1108e-13),
    2: (0.0, -0.00029359, 4.1702e-06, -2.7005e-08, 1.0405e-10, -1.2023e-13),
    7: (0.0, -2.8259e-05, -3.0888e-07, 1.5259e-08, -4.2376e-12, -1.7372e-12),
    8: (0.0, 1.8117e-05, -5.9006e-07, 2.2844e-08, -2.7991e-11, -2.9793e-12),
    10: (0.0, 0.00011948, -3.0187e-08, 5.5602e-08, -6.5552e-10, 1.8843e-12),
    11: (0.0, 0.00010599, 6.4722e-07, 8.4444e-09, 4.393e-10, -4.3584e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-366.074, 1.4, 1.7545),  # 1
        (30.699, 1.0, None),
        (24.261, 2.2, 1.84666),
        (31.802, d4, None),
        (16.464, 1.8, 1.8335),  # 5
        (11.941, 1.0, None),
        (13.63, 4.7, 1.5817),
        (-22.818, 1.0, None),
        (INF, d9, None),
        (-28.037, 2.8, 1.84666),  # 10
        (-20.959, 3.3, None),
        (-15.69, 1.1, 1.67),
        (619.748, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5455714A/embodiment-2")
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
