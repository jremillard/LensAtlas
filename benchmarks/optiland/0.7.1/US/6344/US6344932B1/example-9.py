"""Zoom lens, 9 elements, 1 to 9.67 mm, f/1.66 to 2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (0.14, 2.77, 1.15, 0.61, 0.842062),
    2: (2.12, 0.78, 0.52, 1.24, 0.847781),
    3: (2.5, 0.41, 1.31, 0.45, 0.832864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.01551, -0.281172, -0.111985, 0.987701, -0.174141, -2.23489),
    12: (-1.60892, 0.0317184, 0.000434082, -0.00248323, -0.00018695, 0.0),
    13: (5.90854, 0.00342485, 0.0132589, -0.0136387, 0.0043338, 0.0),
    16: (-9.54777, 0.136056, -0.100685, -0.0190478, 0.123168, -0.078085),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (7.506, 0.19, 1.84666),  # 1
        (3.741, 0.98, 1.696797),
        (-38.186, 0.05, None),
        (3.371, 0.61, 1.696797),
        (8.534, d5, None),  # 5
        (4.957, 0.14, 1.882997),
        (1.116, 0.46, None),
        (-1.299, 0.26, 1.66532),
        (1.712, 0.42, 1.84666),
        (25.797, d10, None),  # 10
        (INF, 0.22, None),
        (1.266, 0.9, 1.552324),
        (-5.872, 0.04, None),
        (2.151, 0.15, 1.84666),
        (1.168, d15, None),  # 15
        (1.855, 0.51, 1.496999),
        (-4.945, d17, None),
        (INF, 0.44, 1.5168),
        (INF, 0.18, 1.55232),
        (INF, 0.21, 1.55671),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-9")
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
