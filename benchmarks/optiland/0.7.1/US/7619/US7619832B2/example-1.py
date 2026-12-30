"""Zoom lens, 7 elements, 6.31 to 10.56 mm, f/3.55 to 4.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (8.34, 5.0, 0.530116),
    2: (2.94, 6.85, 0.526121),
    3: (1.0, 7.95, 0.53318),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.0664966, 0.000174069, 0.000467119, -0.000147826, 2.16085e-05),
    10: (4.27738, 0.00259427, 0.000136497, -1.57732e-05, 1.27714e-05),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (13.345, 1.0, 1.6968),  # 1
        (8.327, 3.41, None),
        (INF, 12.0, 1.7725),
        (INF, 0.72, None),
        (-13.225, 1.5, 1.84666),  # 5
        (-11.139, 0.7, 1.48749),
        (225.227, d7, None),
        (INF, 0.3, None),
        (4.545, 2.2, 1.7432),
        (-12.519, 0.3, None),  # 10
        (-10.045, 1.0, 1.69895),
        (4.176, 0.2, None),
        (7.146, 2.0, 1.6968),
        (131.113, d14, None),
        (11.679, 1.5, 1.48749),  # 15
        (27.893, 1.0, None),
        (INF, 1.25, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619832B2/example-1")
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
