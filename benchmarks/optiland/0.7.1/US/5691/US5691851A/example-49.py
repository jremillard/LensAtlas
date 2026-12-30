"""Zoom lens, 13 elements, 29 to 100.99 mm, f/3.18 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18, d24
    1: (9.48, 1.8, 2.92, 11.64, 6.998774),
    2: (5.91, 5.37, 2.15, 5.17, 25.34847),
    3: (2.28, 9.0, 0.46, 0.97, 57.26021),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-18.93, -1.146e-06, 6.913e-08),
}  # fmt: skip


def rows(d4, d9, d12, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-85.15, 1.3, 1.77249),  # 1
        (23.07, 2.72, None),
        (29.02, 2.5, 1.80518),
        (85.84, d4, None),
        (42.56, 1.0, 1.80518),  # 5
        (17.54, 3.1, 1.48749),
        (-210.28, 0.2, None),
        (21.73, 3.0, 1.58312),
        (-60.88, d9, None),
        (-22.03, 1.0, 1.71999),  # 10
        (25.73, 2.5, 1.68893),
        (-55.05, d12, None),
        (INF, 1.1, None),
        (268.33, 1.8, 1.80518),
        (-50.17, 0.12, None),  # 15
        (94.21, 1.1, 1.84665),
        (20.33, 3.9, 1.48749),
        (-20.09, d18, None),
        (-66.99, 2.2, 1.84665),
        (-32.55, 2.02, None),  # 20
        (-40.85, 1.5, 1.77249),
        (383.87, 4.0, None),
        (-16.57, 1.5, 1.77249),
        (-140.37, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-49")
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
