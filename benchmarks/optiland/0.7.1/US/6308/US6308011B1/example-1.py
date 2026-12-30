"""Zoom lens, 7 elements, 5.29 to 15.47 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (14.69, 4.15, 3.781801),
    2: (3.67, 13.72, 3.779706),
    3: (1.73, 18.65, 3.77699),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.403496, -8.5261e-05, -2.58782e-06, -3.95466e-08, -2.09606e-09),
    13: (-102.695, 0.00039293, 2.17609e-05, 1.74621e-06, -9.34319e-08),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (11.1, 1.4, 1.6935),  # 1
        (7.152, 2.7, None),
        (123.673, 0.8, 1.8061),
        (5.756, 1.2, None),
        (7.656, 2.32, 1.84666),  # 5
        (20.406, d6, None),
        (INF, 1.5, None),
        (6.212, 2.25, 1.834),
        (-96.25, 0.19, None),
        (-22.222, 1.9, 1.84666),  # 10
        (6.352, 1.1, None),
        (8.942, 2.0, 1.6935),
        (-35.122, d13, None),
        (11.508, 1.3, 1.48749),
        (78.476, 0.65, None),  # 15
        (INF, 3.44, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6308011B1/example-1")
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
