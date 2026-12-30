"""Zoom lens, 3 elements, 36.2 to 67.74 mm, f/3.6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (5.71, 25.48, 5.497312),
    2: (6.29, 14.85, 36.238669),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.000107, -5.08e-07, -1.57e-08),
    4: (0.0, -1.51e-05, -9.39e-08, 0.0),
    6: (0.0, -2.12e-06, -3.53e-08, 0.0),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (33.42, 1.6, 1.80518),  # 1
        (20.31, d2, None),
        (238.31, 3.0, 1.49831),
        (-11.57, 1.0, None),
        (INF, d5, None),  # 5
        (-15.98, 1.7, 1.72916),
        (-79.26, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305148A/example-10")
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
print(json.dumps(out))
