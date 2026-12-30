"""Zoom lens for a video camera, 10 elements, 1 to 9.68 mm, f/1.66 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d15, d18, d22
    1: (0.12, 1.56, 0.31, 1.06, 1.07, 0.1227),
    2: (1.17, 0.48, 0.87, 0.71, 1.43, 0.1071),
    3: (2.62, 0.15, 0.17, 1.32, 0.82, 0.1173),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-1.61884, 0.0209017, 0.00798834, 0.0017075, -0.0015634),
    13: (-8.84974, 0.000109873, 0.0192843, -0.00295958, -0.00275818),
}  # fmt: skip


def rows(d5, d10, d11, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (7.331, 0.19, 1.84666),  # 1
        (3.495, 0.88, 1.696797),
        (-48.032, 0.04, None),
        (3.109, 0.58, 1.696797),
        (7.827, d5, None),  # 5
        (6.781, 0.12, 1.882997),
        (0.799, 0.42, None),
        (-1.219, 0.17, 1.583126),
        (1.219, 0.35, 1.84666),
        (27.743, d10, None),  # 10
        (INF, d11, None),
        (1.261, 0.89, 1.583126),
        (-3.036, 0.04, None),
        (1.978, 0.13, 1.92286),
        (1.192, d15, None),  # 15
        (2.549, 0.74, 1.654115),
        (-1.181, 0.12, 1.84666),
        (-3.237, d18, None),
        (INF, 0.38, 1.5168),
        (INF, 0.15, 1.55232),  # 20
        (INF, 0.18, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587280B2/example-6")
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
