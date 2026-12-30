"""Zoom lens, 6 elements, 39.34 to 110.45 mm, f/4.14 to 11.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (16.4, 7.008078),
    2: (7.77, 33.961248),
    3: (3.19, 74.137999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (6.727, -0.00016855, -1.0574e-06, -9.4838e-09, -7.2298e-11, 0.0),
    8: (7.4399, 7.9041e-05, 4.5234e-07, -1.7238e-10, 6.0203e-11, -3.1965e-14),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (250.0, 1.3, 1.7847),  # 1
        (48.65, 1.5, None),
        (26.88, 2.3, 1.5254),
        (28.89, 5.21, None),
        (194.61, 3.5, 1.4875),  # 5
        (-12.35, 1.2, None),
        (INF, d7, None),
        (-28.59, 2.52, 1.5254),
        (-20.13, 2.52, None),
        (-18.16, 1.38, 1.4875),  # 10
        (-28.62, 3.8, None),
        (-12.11, 1.71, 1.6968),
        (-31.51, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6459536B2/example-2")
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
