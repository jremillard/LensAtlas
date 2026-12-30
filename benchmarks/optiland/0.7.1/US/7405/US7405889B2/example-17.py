"""Zoom lens, 6 elements, 5.91 to 17.04 mm, f/3.13 to 5.39. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9
    1: (12.66, 6.05),
    2: (5.55, 9.75),
    3: (1.37, 16.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.704, 0.00020191, -1.9189e-07, 1.2031e-08, -7.4178e-10),
    6: (-3.131, 0.00354289, -4.52245e-05, -4.77798e-06, 5.17175e-07),
    9: (-10.671, 0.00218272, 0.000427937, -6.90882e-05, 7.84657e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (37.691, 1.2, 1.80495),  # 1
        (4.362, 2.33, None),
        (8.294, 1.62, 1.84666),
        (16.326, d4, None),
        (INF, -0.26, None),  # 5
        (4.526, 4.2, 1.51603),
        (92.786, 1.05, 1.8081),
        (8.55, 1.08, 1.51603),
        (-30.01, d9, None),
        (110.638, 0.76, 1.497),  # 10
        (123.617, 2.26, None),
        (INF, 0.76, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-17")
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
