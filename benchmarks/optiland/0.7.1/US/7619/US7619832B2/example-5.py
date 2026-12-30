"""Zoom lens, 7 elements, 6.01 to 11.99 mm, f/3.55 to 4.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (9.85, 5.0, 0.948855),
    2: (3.04, 7.35, 0.954176),
    3: (1.0, 8.76, 0.948971),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0339452, 2.47151e-05, 0.000170872, -4.04778e-05, 6.93891e-06),
    10: (-3522.43, 0.00221925, 0.000125471, 3.61107e-05, 6.0943e-07),
    15: (-17.332, 0.000140872, 0.000309883, 0.0, 0.0),
    16: (-143.76, -0.00134966, 0.000476635, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (13.377, 1.0, 1.6968),  # 1
        (8.661, 3.2, None),
        (INF, 12.0, 1.7725),
        (INF, 0.72, None),
        (-11.096, 1.5, 1.84666),  # 5
        (-9.619, 0.6, 1.48749),
        (53.531, d7, None),
        (INF, 0.3, None),
        (4.117, 2.1, 1.6935),
        (-136.716, 0.3, None),  # 10
        (-1001.639, 1.0, 1.80518),
        (3.673, 0.2, None),
        (5.134, 1.6, 1.64769),
        (-31.878, d14, None),
        (-8.349, 0.8, 1.58306),  # 15
        (-11.353, 1.2, None),
        (INF, 1.25, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619832B2/example-5")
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
