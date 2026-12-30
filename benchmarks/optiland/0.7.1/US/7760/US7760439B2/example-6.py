"""Zoom lens, 5 elements, 4.5 to 12.8 mm, f/3.2 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (8.7, 2.407, 3.148),
    2: (3.241, 6.207, 3.021),
    3: (1.2, 10.06, 2.958),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00159, -2.27e-05, -6.39e-07, 2.58e-08),
    3: (0.0, -0.000805, -0.000284, 8.24e-08, 2.48e-07),
    4: (0.0, 7.26e-05, -0.000427, 2.03e-05, -4.13e-07),
    6: (0.0, -0.00378, -0.000665, -8.12e-05, -3.08e-05),
    7: (0.0, 0.0104, -0.00347, 0.000374, -2.49e-05),
    8: (0.0, 0.000162, -0.000924, 0.000122, 7.93e-05),
    9: (0.0, -0.00697, 0.00303, -0.000557, 0.00023),
    10: (0.0, 0.00255, 7.64e-05, -8.03e-06, 6.51e-07),
    11: (0.0, 0.00277, 0.000186, -2.56e-05, 1.94e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-23.793, 0.8, 1.7725),  # 1
        (4.496, 0.931, None),
        (6.117, 1.425, 1.80518),
        (17.663, d4, None),
        (INF, 0.2, None),  # 5
        (3.383, 1.804, 1.61154),
        (-4.476, 0.352, None),
        (25.245, 0.8, 1.80518),
        (2.703, d9, None),
        (125.496, 1.101, 2.0017),  # 10
        (-24.236, d11, None),
        (INF, 0.3, 1.5168),
        (INF, 0.54, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7760439B2/example-6")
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
