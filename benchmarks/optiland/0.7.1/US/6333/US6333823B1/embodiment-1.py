"""Zoom lens, 9 elements, 8.5 to 24.35 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d8, d9, d18, d20
    1: (2.8, 23.921, 9.922, 5.025, -2e-06),
    2: (6.401, 20.32, 8.833, 6.114, 0.00029),
    3: (14.499, 12.222, 0.97, 13.977, 0.000182),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -6.054e-05, -9.024e-07, 2.034e-08),
}  # fmt: skip


def rows(d2, d8, d9, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (27.696, 5.937, 1.48749),  # 1
        (167.538, d2, None),
        (18.38, 1.8, 1.804),
        (7.732, 4.964, None),
        (-30.66, 1.7, 1.7725),  # 5
        (48.086, 0.1, None),
        (14.769, 2.353, 1.84666),
        (22.47, d8, None),
        (INF, d9, None),
        (20.617, 2.448, 1.744),  # 10
        (-53.552, 0.1, None),
        (12.066, 3.3, 1.51633),
        (-22.254, 1.8, 1.84666),
        (-1697.493, 5.213, None),
        (-59.214, 1.6, 1.80518),  # 15
        (7.5, 2.427, None),
        (11.763, 2.8, 1.72151),
        (-43.306, d18, None),
        (INF, 3.79, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-1")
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
