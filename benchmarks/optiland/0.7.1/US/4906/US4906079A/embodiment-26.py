"""Zoom lens, 10 elements, 12.51 to 62.542 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.63  # no value depends on it

POSITIONS = {  # d5, d9, d11, d27
    1: (1.0, 1.0, 42.654, 1.893684),
    2: (24.422, 7.141, 13.091, 1.925483),
    3: (40.854, 0.8, 3.0, 1.890861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 6.5593e-06, 6.142e-08, 1.6792e-10, -7.3747e-12),
}  # fmt: skip


def rows(d5, d9, d11, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (107.9237, 2.2, 1.80518),  # 1
        (58.0932, 11.5, 1.60311),
        (-210.5191, 0.15, None),
        (50.512, 4.0, 1.6968),
        (78.9778, d5, None),  # 5
        (43.9146, 1.0, 1.7725),
        (19.0917, 6.0, None),
        (-28.6378, 1.0, 1.6968),
        (64.7065, d9, None),
        (41.5028, 2.2, 1.84666),  # 10
        (147.4678, d11, None),
        (INF, 10.0, None),
        (24.0942, 3.0, 1.7725),
        (46.1095, 17.8082, None),
        (662.2276, 3.7, 1.7859),  # 15
        (-52.2952, 0.15, None),
        (40.7902, 6.0, 1.6516),
        (-17.3469, 1.2, 1.80518),
        (-84.4448, 2.0, None),
        (INF, 9.8, 1.51633),  # 20
        (INF, 7.35, 1.54771),
        (INF, 1.0, 1.51633),
        (INF, 0.3, None),
        (INF, 6.2, 1.60311),
        (INF, 0.9, None),  # 25
        (INF, 1.7, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-26")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
