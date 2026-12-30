"""Zoom lens, 8 elements, 39.35 to 86.63 mm, f/3.56 to 7.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (11.131, 5.976588),
    2: (5.678, 21.90368),
    3: (2.04, 45.299533),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -4.0802208e-05, -2.3185547e-07, 2.1236418e-09, -5.1349555e-11, -5.2008093e-13),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (19.696, 3.2, 1.54072),  # 1
        (-5523.946, 0.7, None),
        (-37.888, 2.36, 1.834),
        (44.635, 3.79, None),
        (-104.751, 1.7, 1.584),  # 5
        (-124.708, 2.24, None),
        (42.602, 3.65, 1.4931),
        (-18.189, 1.2, None),
        (INF, 1.0, None),
        (44.912, 1.0, 1.5168),  # 10
        (170.569, d11, None),
        (-31.515, 2.7, 1.70055),
        (-18.608, 3.81, None),
        (-17.762, 1.5, 1.805),
        (-118.068, 3.7, None),  # 15
        (-14.87, 1.8, 1.717),
        (-28.071, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6101045A/embodiment-2")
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
