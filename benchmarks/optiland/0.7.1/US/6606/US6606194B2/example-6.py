"""Zoom lens, 11 elements, 1 to 9.75 mm, f/1.85 to 2.25. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d17, d22
    1: (0.15, 2.85, 1.86, 0.3035464),
    2: (2.22, 0.78, 1.11, 1.060006),
    3: (2.8, 0.19, 1.89, 0.3122319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-13.16, 0.02207, -0.009331, -0.00157, 0.002801),
    14: (-0.4979, -0.01037, 0.0001652, 0.0005116, 0.0),
    18: (-1.937, 0.01339, -0.0114, 0.0123, -0.0002217),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (13.453, 0.18, 1.84666),  # 1
        (4.446, 1.29, 1.69679),
        (-13.988, 0.04, None),
        (3.223, 0.6, 1.77249),
        (6.152, d5, None),  # 5
        (5.79, 0.14, 1.88299),
        (1.116, 0.53, None),
        (-1.274, 0.12, 1.6935),
        (1.679, 0.44, 1.84666),
        (-8.414, d10, None),  # 10
        (3.966, 0.29, 1.6691),
        (23.81, 0.24, None),
        (INF, 0.33, None),
        (1.637, 0.45, 1.58312),
        (-14.062, 0.02, None),  # 15
        (2.342, 0.14, 1.84666),
        (1.365, d17, None),
        (2.331, 0.6, 1.58312),
        (-1.69, 0.12, 1.84666),
        (-3.598, 0.71, None),  # 20
        (INF, 0.88, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606194B2/example-6")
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
