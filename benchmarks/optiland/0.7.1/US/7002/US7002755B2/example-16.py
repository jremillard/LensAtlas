"""Zoom lens, 5 elements, 5.943 to 11.468 mm, f/3.7 to 5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10
    1: (7.41, 7.75),
    2: (3.96, 9.51),
    3: (1.35, 12.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.465, -3.25794e-11, 3.11677e-13, 8.29472e-07),
    6: (-0.64, -2.72851e-07, 6.13668e-06, 5.7305e-06),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (24.168, 1.2, 1.7725),  # 1
        (3.625, 1.71, None),
        (5.714, 1.68, 1.7552),
        (10.18, d4, None),
        (INF, -0.35, None),  # 5
        (3.233, 1.43, 1.58313),
        (6.623, 0.8, 1.80809),
        (3.386, 0.44, None),
        (11.388, 1.55, 1.618),
        (-6.894, d10, None),  # 10
        (INF, 1.4, 1.51633),
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, 0.2, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7002755B2/example-16")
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
