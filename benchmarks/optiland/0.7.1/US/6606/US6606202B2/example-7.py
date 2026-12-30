"""Zoom lens, 12 elements, 3.75 to 36.48 mm, f/1.85 to 2.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.6, 10.3, 4.22, 3.42, 1.788349),
    2: (5.45, 5.45, 1.89, 5.75, 1.785072),
    3: (10.3, 0.59, 4.54, 3.1, 1.808857),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.12914, 1.3372e-05, -1.6859e-05, -1.8417e-06, -2.1736e-07),
    11: (-0.92616, -5.5199e-05, 3.4183e-06, -3.7245e-07, 1.3773e-08),
    17: (-5.9992, 5.8365e-05, 4.8033e-06, -1.3664e-06, 7.7664e-08),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (53.219, 1.0, 1.84666),  # 1
        (13.909, 5.05, 1.60311),
        (-58.975, 0.17, None),
        (13.442, 2.49, 1.883),
        (49.007, d5, None),  # 5
        (46.478, 0.5, 1.883),
        (3.872, 2.0, None),
        (-6.02, 0.5, 1.6691),
        (5.068, 2.03, 1.84666),
        (-58.52, d10, None),  # 10
        (8.643, 1.8, 1.8061),
        (-565.779, 0.9, None),
        (INF, 0.9, None),
        (17.755, 0.5, 1.84666),
        (5.706, 2.01, 1.48749),  # 15
        (99.482, d16, None),
        (11.821, 2.59, 1.58313),
        (-6.181, 0.5, 1.84666),
        (-10.379, d19, None),
        (INF, 3.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606202B2/example-7")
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
