"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.32 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (28.083, 2.2, 6.0, 5.0, 9.43748),
    2: (13.192, 17.091, 2.604, 8.396, 9.437429),
    3: (2.0, 28.283, 5.418, 5.582, 9.436683),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00021902, -6.3326e-07, -3.4594e-08),
    10: (0.0, -1.7178e-05, -8.2204e-08, -8.7576e-11),
    14: (0.0, -0.00011222, 8.1929e-08, 9.8703e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (30.516, 1.5, 1.84666),  # 1
        (19.677, 1.3, None),
        (21.111, 5.1, 1.713),
        (-624.025, d4, None),
        (-33.103, 1.1, 1.7725),  # 5
        (8.599, 3.0, None),
        (17.926, 2.3, 1.84666),
        (48.178, d8, None),
        (INF, d9, None),
        (15.002, 4.8, 1.7725),  # 10
        (-98.832, 4.4, None),
        (-23.994, 1.5, 1.84666),
        (22.588, 1.7, None),
        (25.915, 4.2, 1.691),
        (-16.278, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-1")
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
