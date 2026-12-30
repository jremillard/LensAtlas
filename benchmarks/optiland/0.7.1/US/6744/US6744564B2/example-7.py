"""Zoom lens, 6 elements, 1 to 2.851 mm, f/2.65 to 4.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (2.98, 0.56, 0.2),
    2: (0.93, 1.68, 0.3),
    3: (0.33, 3.07, 0.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.07559, 0.018175, -0.041479),
    6: (0.0, -0.076156, 0.013955, -0.23422),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-220.166, 0.15, 1.7725),  # 1
        (1.244, 0.44, None),
        (2.559, 0.4, 1.84666),
        (6.846, d4, None),
        (INF, 0.27, None),  # 5
        (0.889, 0.55, 1.8061),
        (4.149, 0.15, 1.84666),
        (0.719, 0.11, None),
        (2.17, 0.4, 1.7725),
        (-8.691, d10, None),  # 10
        (2.917, 0.4, 1.48749),
        (-3.604, d12, None),
        (INF, 0.18, 1.51633),
        (INF, 0.33, 1.54771),
        (INF, 0.18, None),  # 15
        (INF, 0.17, 1.51633),
        (INF, 0.27, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744564B2/example-7")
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
