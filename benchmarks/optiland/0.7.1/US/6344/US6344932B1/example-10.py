"""Zoom lens, 9 elements, 1 to 9.67 mm, f/1.66 to 2.8. Optiland 0.7.1.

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
    1: (0.14, 2.32, 1.29, 0.61, 0.9215962),
    2: (1.75, 0.71, 0.53, 1.37, 0.9281724),
    3: (2.05, 0.41, 1.36, 0.54, 0.9621111),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-5.38335, -0.246508, -0.199581, 1.21619, -2.03661, 2.20802),
    12: (-1.81605, 0.0362631, -0.000415138, -0.00481746, 0.00290392, 0.0),
    13: (5.96573, 0.0112156, 0.0114591, -0.0101287, 0.0046139, 0.0),
    16: (-8.87984, 0.136771, -0.0973892, -0.0239742, 0.1186, -0.0681917),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (5.946, 0.19, 1.84666),  # 1
        (3.16, 1.08, 1.62041),
        (-36.488, 0.05, None),
        (2.933, 0.7, 1.696797),
        (9.589, d5, None),  # 5
        (8.034, 0.14, 1.882997),
        (0.992, 0.43, None),
        (-1.391, 0.26, 1.696797),
        (1.011, 0.36, 1.84666),
        (6.499, d10, None),  # 10
        (INF, 0.22, None),
        (1.326, 0.92, 1.552324),
        (-5.306, 0.04, None),
        (1.903, 0.15, 1.92286),
        (1.201, d15, None),  # 15
        (1.831, 0.58, 1.496999),
        (-5.134, d17, None),
        (INF, 0.44, 1.5168),
        (INF, 0.18, 1.55232),
        (INF, 0.21, 1.55671),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-10")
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
