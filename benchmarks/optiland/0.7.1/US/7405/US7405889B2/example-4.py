"""Zoom lens, 5 elements, 5.923 to 11.492 mm, f/3.61 to 5.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (6.09, 7.1, 1.22),
    2: (3.53, 8.99, 1.21),
    3: (1.3, 12.17, 1.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.13, 0.00183732, -2.30469e-05, 4.01044e-06, -1.91354e-07),
    6: (-0.345, -5.9887e-05, 6.13929e-06, -2.9642e-06, 8e-07),
    9: (0.0, 0.0041618, 9.375e-05, 6.17499e-05, 1.48794e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (76.65, 1.2, 1.8061),  # 1
        (3.276, 1.4, None),
        (6.251, 1.7, 1.84666),
        (16.782, d4, None),
        (INF, -0.2, None),  # 5
        (4.384, 2.3, 1.6935),
        (300.0, 0.8, 1.84666),
        (6.297, 2.4, 1.48749),
        (-13.015, d9, None),
        (INF, 1.3, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-4")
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
