"""Zoom lens, 10 elements, 1 to 6 mm, f/1.85 to 2.04. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d16, d21
    1: (0.2, 2.35, 0.31, 1.14, 0.594671),
    2: (1.79, 0.76, 0.81, 0.64, 0.590207),
    3: (2.24, 0.3, 0.63, 0.82, 0.592697),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.654, -0.05235, -0.01093, 0.01205, -0.01465),
    19: (-0.5996, 0.02686, -0.006032, -0.01379, -0.00186),
}  # fmt: skip


def rows(d5, d11, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (6.215, 0.28, 1.846659),  # 1
        (3.9, 1.42, 1.603112),
        (-111.124, 0.04, None),
        (2.879, 0.84, 1.603112),
        (6.193, d5, None),  # 5
        (5.998, 0.12, 1.806098),
        (0.991, 0.46, None),
        (-2.633, 0.12, 1.806098),
        (2.041, 0.21, None),
        (2.343, 0.44, 1.846659),  # 10
        (42.205, d11, None),
        (INF, 0.27, None),
        (2.27, 0.73, 1.583126),
        (-1.862, d14, None),
        (-6.532, 0.2, 1.806098),  # 15
        (2.829, d16, None),
        (1.873, 0.15, 1.846659),
        (1.085, 0.85, 1.583126),
        (-2.044, 0.49, None),
        (INF, 1.05, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094312A/lens-table-16")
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
