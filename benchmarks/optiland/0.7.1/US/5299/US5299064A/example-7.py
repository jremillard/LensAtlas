"""Zoom lens, 11 elements, 1 to 7.54 mm, f/2.05 to 2.88. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.19, 2.18, 0.76, 0.43, 0.223027),
    2: (1.39, 0.98, 0.39, 0.8, 0.2135717),
    3: (2.1, 0.27, 0.85, 0.33, 0.2194686),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0542644, -0.0109067, -0.0108029),
    17: (0.0, 0.0369499, -0.0411997, -0.189899),
    19: (0.0, 0.00508881, 0.356197, -0.707432),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (9.869, 0.1488, 1.80518),  # 1
        (2.81, 0.6364, 1.51633),
        (-9.2781, 0.0331, None),
        (2.565, 0.4298, 1.804),
        (11.1441, d5, None),  # 5
        (-18.9651, 0.0826, 1.883),
        (0.8429, 0.3192, None),
        (-1.472, 0.0826, 1.51742),
        (1.1074, 0.2893, 1.84666),
        (17.5299, d10, None),  # 10
        (INF, 0.17, None),
        (1.3497, 0.4793, 1.58913),
        (-106.56, d13, None),
        (1.5714, 0.0826, 1.84666),
        (0.8573, 0.0264, None),  # 15
        (0.9262, 0.5455, 1.58913),
        (-3.56258, d17, None),
        (-5.1552, 0.0992, 1.8061),
        (6.52315, 0.4959, None),
        (INF, 0.876, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5299064A/example-7")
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
