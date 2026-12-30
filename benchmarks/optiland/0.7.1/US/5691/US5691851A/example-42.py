"""Zoom lens, 15 elements, 29 to 100.99 mm, f/3.52 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d21, d27
    1: (8.61, 1.8, 4.16, 13.36, 7.058737),
    2: (5.52, 6.04, 3.18, 6.4, 24.97733),
    3: (1.29, 12.38, 0.81, 1.23, 56.89598),
}

ASPHERES = {  # surface: K, A4, A6
    21: (-0.1196, 2.531e-05, 8.288e-08),
}  # fmt: skip


def rows(d6, d11, d14, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-237.63, 1.3, 1.804),  # 1
        (33.35, 1.72, None),
        (64.78, 1.2, 1.71299),
        (26.36, 0.56, None),
        (28.91, 2.5, 1.80518),  # 5
        (72.21, d6, None),
        (37.52, 1.0, 1.80518),
        (17.7, 2.8, 1.51633),
        (-502.1, 0.2, None),
        (22.01, 2.7, 1.60311),  # 10
        (-68.45, d11, None),
        (-24.97, 1.0, 1.71999),
        (16.77, 2.5, 1.68893),
        (-86.83, d14, None),
        (INF, 1.1, None),  # 15
        (-65.07, 0.8, 1.48749),
        (20.49, 2.23, 1.834),
        (-50.9, 0.2, None),
        (81.08, 1.1, 1.84665),
        (13.78, 4.66, 1.58312),  # 20
        (-30.25, d21, None),
        (-44.8, 3.0, 1.84665),
        (-22.73, 0.2, None),
        (-27.73, 1.3, 1.804),
        (-118.33, 3.8, None),  # 25
        (-21.19, 1.5, 1.77249),
        (-1377.12, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-42")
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
