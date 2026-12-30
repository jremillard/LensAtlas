"""Zoom lens, 10 elements, 39.14 to 106.8 mm, f/4.1 to 8.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d13, d19
    1: (1.47, 3.79, 14.45, 7.033408),
    2: (8.96, 6.17, 4.19, 35.160056),
    3: (11.98, 6.11, 1.2, 52.931259),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 1.49015e-05, 2.66283e-07, -4.77134e-09),
}  # fmt: skip


def rows(d4, d7, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-31.762, 1.2, 1.80518),  # 1
        (-68.184, 0.15, None),
        (34.373, 2.23, 1.713),
        (-80.12, d4, None),
        (-22.044, 1.2, 1.51633),  # 5
        (-20.428, 0.48, None),
        (INF, d7, None),
        (-15.254, 0.8, 1.58913),
        (46.823, 2.79, 1.80518),
        (-56.423, 2.3, None),  # 10
        (29.576, 1.0, 1.84666),
        (12.817, 4.8, 1.58313),
        (-18.966, d13, None),
        (-22.913, 2.8, 1.84666),
        (-17.489, 0.25, None),  # 15
        (-22.41, 1.3, 1.6968),
        (-110.884, 3.12, None),
        (-22.53, 1.5, 1.6968),
        (-132.448, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-3")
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
