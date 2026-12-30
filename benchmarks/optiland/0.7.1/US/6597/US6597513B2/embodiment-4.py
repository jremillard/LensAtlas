"""Zoom lens, 6 elements, 8 to 22.2 mm, f/2.7 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (17.38, 4.59, 4.17, -0.010094),
    2: (7.92, 10.83, 3.69, -0.010635),
    3: (2.5, 19.96, 2.99, -0.026428),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.00015872, 4.4437e-07, -4.6622e-08),
    6: (0.0, -0.00018809, 0.0, 0.0),
    7: (0.0, 0.0001299, 0.0, 0.0),
    11: (0.0, -0.000154, 2.005e-06, -3.4241e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (323.245, 0.9, 1.804),  # 1
        (7.947, 2.75, None),
        (31.421, 2.3, 1.80518),
        (-75.831, d4, None),
        (INF, 1.0, None),  # 5
        (9.59, 3.2, 1.5924),
        (-19.086, 0.17, None),
        (17.125, 2.25, 1.804),
        (-45.862, 3.02, 1.72825),
        (5.699, d10, None),  # 10
        (41.711, 2.8, 1.58913),
        (-18.4, d12, None),
        (INF, 2.7, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597513B2/embodiment-4")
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
