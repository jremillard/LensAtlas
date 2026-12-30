"""Zoom lens, 9 elements, 6.9 to 38.8 mm, f/1.44 to 2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.6, 13.523, 3.589, 3.892, 0.131582),
    2: (7.48, 6.644, 2.2, 5.281, 0.131092),
    3: (12.823, 1.3, 5.481, 2.0, 0.132286),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00025835, -3.0075e-06, -3.2127e-08),
    16: (0.0, -0.00036853, 7.4935e-06, -5.2612e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (41.7937, 1.2, 1.84666),  # 1
        (22.8622, 4.1, 1.60311),
        (-118.8556, 0.2, None),
        (19.1412, 3.0, 1.60311),
        (73.3694, d5, None),  # 5
        (80.3217, 0.9, 1.6968),
        (7.7697, 2.8, None),
        (-11.2903, 0.8, 1.60311),
        (10.5774, 2.0, 1.84666),
        (37.1339, d10, None),  # 10
        (INF, 1.7, None),
        (7.95, 4.6, 1.6968),
        (-30.1367, 0.2, None),
        (29.28, 3.7303, 1.84666),
        (6.0792, d15, None),  # 15
        (7.5823, 3.1, 1.60311),
        (-32.4893, d17, None),
        (INF, 6.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-8")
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
