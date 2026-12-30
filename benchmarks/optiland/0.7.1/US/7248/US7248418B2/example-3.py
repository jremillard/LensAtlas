"""Zoom lens, 9 elements, 5.64 to 16.8 mm, f/2.13 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d7, d15, d19, d21
    1: (1.5, 12.31, 3.17, 0.7, 0.602537),
    2: (6.6, 2.71, 1.4, 6.97, 0.613449),
    3: (4.01, 0.8, 0.88, 12.0, 0.576146),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (14.9021, -0.00374979, -0.000223417, 1.27559e-05, -3.03564e-06),
    15: (0.294165, 0.000467205, -0.000133565, 1.28139e-05, -1.54544e-06),
    16: (-4707610.0, 0.00690793, -0.000309883, 9.86846e-05, -1.24701e-06),
    17: (-3933610.0, 0.0054911, -0.000123267, -1.25373e-06, 2.4677e-05),
}  # fmt: skip


def rows(d4, d7, d15, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (26.248, 0.8, 1.696797),  # 1
        (11.139, 2.5, None),
        (INF, 10.0, 1.696797),
        (INF, d4, None),
        (-34.597, 0.7, 1.603112),  # 5
        (43.046, 1.4, 1.805181),
        (-140.373, d7, None),
        (INF, 0.7, None),
        (5.194, 2.0, 1.48749),
        (-164.837, 0.25, None),  # 10
        (-14.903, 1.7, 1.666718),
        (-4.462, 0.6, 1.834),
        (-64.758, 0.2, None),
        (13.569, 2.0, 1.48749),
        (-5.014, d15, None),  # 15
        (88.288, 1.2, 1.49171),
        (67.332, 1.0, None),
        (-3.408, 0.7, 1.729157),
        (-12.646, d19, None),
        (INF, 0.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-3")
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
