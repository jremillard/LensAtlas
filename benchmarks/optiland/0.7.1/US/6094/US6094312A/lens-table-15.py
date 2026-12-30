"""Zoom lens, 11 elements, 1 to 6 mm, f/1.85 to 2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d16, d23
    1: (0.2, 2.35, 0.33, 0.84, 0.536),
    2: (1.79, 0.76, 0.8, 0.37, 0.530408),
    3: (2.24, 0.3, 0.59, 0.57, 0.543846),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.659, -0.04141, -0.01082, 0.01125, -0.01238),
}  # fmt: skip


def rows(d5, d11, d14, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (5.85, 0.28, 1.846659),  # 1
        (3.656, 1.36, 1.603112),
        (-165.992, 0.04, None),
        (3.005, 0.74, 1.603112),
        (7.3, d5, None),  # 5
        (7.031, 0.12, 1.806098),
        (0.994, 0.46, None),
        (-2.861, 0.12, 1.806098),
        (2.026, 0.21, None),
        (2.259, 0.44, 1.846659),  # 10
        (38.408, d11, None),
        (INF, 0.27, None),
        (2.089, 0.73, 1.583126),
        (-1.995, d14, None),
        (-4.166, 0.2, 1.806098),  # 15
        (2.611, d16, None),
        (3.368, 0.49, 1.51633),
        (-2.981, 0.04, None),
        (2.034, 0.15, 1.846659),
        (1.16, 0.61, 1.48749),  # 20
        (-5.416, 0.49, None),
        (INF, 1.05, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094312A/lens-table-15")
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
