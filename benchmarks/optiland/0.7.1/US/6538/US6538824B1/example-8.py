"""Zoom lens, 6 elements, 4.5005 to 12.89995 mm, f/2.5948 to 4.5341. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12, d17
    1: (12.53354, 2.53628, 1.50721, 1.2092),
    2: (3.58255, 8.42336, 2.01017, 1.2092),
    3: (1.5, 16.33318, 0.95839, 1.2092),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00033003, -8.0541e-07, 1.0236e-07),
    6: (0.0, -0.00032647, -2.0657e-05, -1.2929e-06),
    9: (0.0, -0.0004601, -5.8571e-06, 2.1198e-06),
}  # fmt: skip


def rows(d4, d10, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (20.9239, 0.5, 1.6935),  # 1
        (4.8243, 3.5, None),
        (6.2574, 1.705, 1.84666),
        (6.9719, d4, None),
        (INF, 1.2, None),  # 5
        (4.4208, 1.9988, 1.8061),
        (50.0, 0.5, 1.80518),
        (3.8298, 0.5, None),
        (10.5816, 1.5384, 1.6935),
        (-29.27, d10, None),  # 10
        (10.3884, 2.4081, 1.48749),
        (-26.9384, d12, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),  # 15
        (INF, 0.75, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6538824B1/example-8")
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
