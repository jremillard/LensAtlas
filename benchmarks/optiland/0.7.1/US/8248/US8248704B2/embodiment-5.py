"""Zoom lens, 14 elements, 1 to 99.72 mm, f/2.02 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d17, d20
    1: (0.55, 17.88, 1.54, 6.04),
    2: (13.84, 4.59, 5.71, 1.87),
    3: (17.17, 1.27, 0.6, 6.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.75343, -0.00136674, 0.000147635, -5.59185e-06, 7.29269e-08),
    14: (-0.966373, 0.00036537, 0.000152783, -5.96449e-06, 0.0),
    20: (-46.602, 0.014005, -0.00536914, 0.000961917, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (28.17, 0.58, 1.84666),  # 1
        (12.607, 2.2, 1.497),
        (-224.136, 0.08, None),
        (12.719, 1.57, 1.834),
        (36.393, d5, None),  # 5
        (11.033, 0.27, 1.883),
        (1.644, 0.8, None),
        (-4.381, 0.27, 1.883),
        (5.849, 0.08, None),
        (4.048, 1.03, 1.94595),  # 10
        (-236.991, d11, None),
        (INF, 0.24, None),
        (8.048, 1.5, 1.58313),
        (-7.802, 0.09, None),
        (470.053, 1.29, 1.56384),  # 15
        (-4.008, 0.27, 1.92286),
        (-5.918, d17, None),
        (-4.475, 0.9, 1.6668),
        (-2.202, 0.38, 1.58313),
        (6.847, d20, None),  # 20
        (14.338, 0.55, 1.48749),
        (-15.593, 0.08, None),
        (4.789, 0.33, 1.84666),
        (2.548, 0.2, None),
        (3.409, 0.75, 1.6968),  # 25
        (-8.949, 1.1, None),
        (INF, 1.04, 1.51633),
        (INF, 1.02, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248704B2/embodiment-5")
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
