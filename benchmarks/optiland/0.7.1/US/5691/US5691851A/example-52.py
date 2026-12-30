"""Zoom lens, 10 elements, 28.86 to 101.62 mm, f/4 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d10, d13, d19
    1: (1.55, 10.9, 1.59, 2.96, 12.65, 7.105257),
    2: (2.04, 7.35, 4.33, 4.56, 4.12, 31.06707),
    3: (2.83, 0.8, 6.76, 6.36, 0.78, 64.37552),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (3.96689, -1.84402e-05, 5.52186e-08, -1.27174e-09),
    13: (-2.97329, -7.57432e-05, 2.46583e-07, -8.50518e-10),
}  # fmt: skip


def rows(d2, d4, d7, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (67.651, 2.4, 1.84666),  # 1
        (-210.243, d2, None),
        (-57.111, 1.2, 1.6968),
        (25.245, d4, None),
        (14.735, 0.9, 1.84666),  # 5
        (11.795, 5.2, 1.48749),
        (-34.908, d7, None),
        (INF, 1.8, None),
        (-20.722, 1.2, 1.80518),
        (-139.003, d10, None),  # 10
        (-601.244, 1.1, 1.84666),
        (55.479, 4.8, 1.8044),
        (-16.038, d13, None),
        (-23.754, 2.2, 1.80518),
        (-18.995, 1.76, None),  # 15
        (-26.193, 1.3, 1.6968),
        (-35.687, 2.16, None),
        (-20.887, 1.4, 1.6968),
        (138.03, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-52")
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
