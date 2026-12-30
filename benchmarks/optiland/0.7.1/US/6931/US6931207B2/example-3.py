"""Zoom lens, 14 elements, 1 to 7.8 mm, f/2.47 to 3.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d22, d27
    1: (0.13, 2.94, 0.32, 1.148104),
    2: (1.93, 0.98, 1.9, 1.34999),
    3: (4.43, 0.12, 4.0, 0.7915871),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (11.2024, -0.00581964, -0.0224651, 0.00623755, -0.0389114),
    11: (5.2862, -0.0073713, 0.00185877, -0.0394514, 0.00611034),
    15: (-0.370683, -0.0124747, 0.00321885, -0.000805549, -0.00379733),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (8.961, 0.24, 1.84666),  # 1
        (5.891, 0.69, 1.603112),
        (92.37, 0.03, None),
        (5.125, 0.49, 1.496999),
        (16.053, d5, None),  # 5
        (7.039, 0.15, 1.772499),
        (1.272, 0.62, None),
        (-30.079, 0.12, 1.719995),
        (2.303, 0.13, None),
        (4.119, 0.43, 1.8331),  # 10
        (-3.544, 0.08, None),
        (-1.879, 0.11, 1.804),
        (-4.765, d13, None),
        (INF, 0.11, None),
        (1.436, 0.54, 1.7433),  # 15
        (7.412, 0.39, 1.60342),
        (1.298, 0.19, None),
        (8.642, 0.11, 1.761821),
        (1.722, 0.49, 1.603112),
        (-5.108, 0.4, None),  # 20
        (3.197, 0.47, 1.43387),
        (-5.439, d22, None),
        (3.081, 0.4, 1.804),
        (-11.224, 0.13, 1.761821),
        (8.659, 0.27, None),  # 25
        (INF, 0.32, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6931207B2/example-3")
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
