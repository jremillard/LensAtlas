"""Zoom lens, 12 elements, 29.18 to 88.82 mm, f/3.75 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d15, d21
    1: (7.6, 5.3, 11.94, 4.746422),
    2: (5.46, 10.56, 5.16, 22.700964),
    3: (2.62, 13.45, 0.99, 52.71751),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.2216, -1.254e-05, 2.253e-08, -5.639e-10),
    11: (6.26902, -6.294e-05, -3.412e-07, -9.389e-09),
    15: (-2.72205, -0.000151, 1.387e-07, -3.214e-09),
}  # fmt: skip


def rows(d5, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-205.07, 2.8, 1.51633),  # 1
        (-42.0, 1.2, 1.804),
        (16.58, 2.34, None),
        (20.25, 4.2, 1.84665),
        (200.06, d5, None),  # 5
        (17.29, 0.9, 1.84665),
        (11.68, 5.2, 1.48749),
        (-20.58, 0.9, 1.84665),
        (-29.72, d9, None),
        (INF, 2.0, None),  # 10
        (-24.06, 2.0, 1.80518),
        (-35.93, 0.73, None),
        (-22.89, 1.3, 1.65159),
        (73.08, 4.0, 1.77249),
        (-13.31, d15, None),  # 15
        (-66.06, 1.2, 1.77249),
        (50.01, 2.26, None),
        (41.36, 2.9, 1.69894),
        (221.99, 5.02, None),
        (-23.64, 1.5, 1.77249),  # 20
        (-173.1, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028716A/lens-table-9")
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
