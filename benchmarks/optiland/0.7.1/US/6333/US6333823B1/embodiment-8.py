"""Zoom lens, 9 elements, 8.27 to 23.6 mm, f/2.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d11, d20, d22
    1: (1.8, 12.243, 9.553, 7.055, 0.00033),
    2: (12.336, 1.708, 1.302, 15.307, -0.000134),
    3: (12.319, 1.724, 0.827, 15.782, 0.000457),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.493e-06, 1.967e-07, 6.97e-11),
    12: (0.0, -0.00015, -6.453e-07, -5.36e-09),
}  # fmt: skip


def rows(d2, d8, d11, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (32.204, 4.78, 1.48749),  # 1
        (769.066, d2, None),
        (23.217, 1.4, 1.757),
        (7.114, 4.402, None),
        (421.841, 1.3, 1.816),  # 5
        (23.859, 0.1, None),
        (10.505, 3.0, 1.84666),
        (15.674, d8, None),
        (INF, 10.0, 1.51633),
        (INF, 1.0, None),  # 10
        (INF, d11, None),
        (9.664, 2.891, 1.58913),
        (-29.254, 0.172, None),
        (22.388, 3.0, 1.48749),
        (-13.085, 1.2, 1.84666),  # 15
        (-37.177, 1.805, None),
        (145.32, 1.3, 1.801),
        (6.679, 2.455, None),
        (12.031, 2.753, 1.7552),
        (126.242, d20, None),  # 20
        (INF, 3.79, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-8")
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
