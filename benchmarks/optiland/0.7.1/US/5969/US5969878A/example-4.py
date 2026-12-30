"""Zoom lens, 9 elements, 5.2 to 14.98 mm, f/2.8 to 4.1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d17, d19, d22
    1: (17.14, 0.96, 1.0, 5.123416),
    2: (7.32, 5.71, 1.18, 5.127677),
    3: (1.6, 14.49, 1.08, 5.124452),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.35582, 0.000188966, -6.89852e-06, 5.65782e-07, -1.40667e-08),
    8: (-0.6293, -6.33333e-06, 1.22896e-06, -2.94688e-08, 0.0),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (14.397, 1.6, 1.6968),  # 1
        (6.347, 2.41, None),
        (-140.592, 0.8, 1.6968),
        (9.554, 1.8, None),
        (18.101, 1.21, 1.82027),  # 5
        (-340.398, d6, None),
        (INF, 0.5, None),
        (7.954, 1.5, 1.6935),
        (43.225, 0.1, None),
        (6.751, 1.25, 1.5168),  # 10
        (8.225, 1.23, None),
        (21.991, 1.4, 1.84666),
        (5.741, 1.15, None),
        (-568.521, 1.18, 1.5168),
        (-11.999, 0.1, None),  # 15
        (8.741, 1.33, 1.48749),
        (32.594, d17, None),
        (15.194, 1.16, 1.48749),
        (223.459, d19, None),
        (INF, 2.0, 1.5168),  # 20
        (INF, 1.1, 1.54072),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969878A/example-4")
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
