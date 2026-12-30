"""Zoom lens, 9 elements, 7.46 to 36.32 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d8, d16, d18, d20
    1: (3.0, 39.19, 9.8, 2.0, 1.327073),
    2: (18.82, 19.06, 13.15, 2.96, 1.328585),
    3: (20.14, 3.58, 28.28, 2.0, 1.327731),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.5664, -0.0001891, -1.7595e-06, -1.421e-08),
    17: (-5.355, 7.372e-05, 1.514e-06, -2.911e-08),
}  # fmt: skip


def rows(d2, d8, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (40.266, 6.0, 1.48749),  # 1
        (-734.702, d2, None),
        (76.424, 1.3, 1.804),
        (11.861, 5.35, None),
        (-67.123, 1.0, 1.7725),  # 5
        (31.704, 1.7, None),
        (23.332, 2.8, 1.84666),
        (100.885, d8, None),
        (INF, 0.8, None),
        (9.818, 2.8, 1.6968),  # 10
        (87.682, 0.3, None),
        (12.726, 2.4, 1.6935),
        (20.514, 0.7, 1.84666),
        (7.404, 1.8, None),
        (-66.106, 1.4, 1.51633),  # 15
        (-18.575, d16, None),
        (19.325, 2.0, 1.8061),
        (45.742, d18, None),
        (INF, 4.0, 1.5188),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6751030B2/example-5")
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
