"""Zoom lens, 13 elements, 1 to 19.89 mm, f/1.65 to 3.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d26
    1: (0.22, 6.7, 0.55, 3.05, 1.246631),
    2: (5.22, 1.7, 2.27, 1.34, 1.244931),
    3: (6.63, 0.3, 0.58, 3.03, 1.227454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-0.425591, 0.0161244, -0.00158627, -0.00144598, 0.000493025),
}  # fmt: skip


def rows(d6, d12, d18, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (15.881, 0.3, 1.846659),  # 1
        (7.848, 0.03, None),
        (8.343, 0.91, 1.603112),
        (-32.225, 0.04, None),
        (5.734, 0.71, 1.603112),  # 5
        (17.103, d6, None),
        (8.558, 0.15, 1.882997),
        (1.523, 0.53, None),
        (-2.005, 0.15, 1.804),
        (5.668, 0.21, None),  # 10
        (5.729, 0.44, 1.846659),
        (-5.729, d12, None),
        (INF, 0.32, None),
        (149.67, 0.62, 1.719995),
        (-4.474, 0.05, None),  # 15
        (5.631, 1.21, 1.696797),
        (-2.54, 0.17, 1.846659),
        (-8.708, d18, None),
        (-3.121, 0.49, 1.846659),
        (-1.891, 0.15, 1.603112),  # 20
        (5.793, d21, None),
        (3.776, 0.15, 1.846659),
        (1.791, 1.33, 1.583126),
        (-2.525, 0.49, None),
        (INF, 0.91, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5847882A/example-11")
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
