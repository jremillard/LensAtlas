"""Zoom lens for a video camera, f = 3.629 to 33.966 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19
    1: (0.5, 9.187, 5.093, 1.0),
    2: (6.82, 2.867, 1.866, 4.227),
    3: (8.886, 0.801, 5.093, 1.0),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.572706, 0.000618988, -7.79164e-05),
    12: (-0.904938, -0.000620804, 5.35921e-07),
    13: (-7.61315, -4.08628e-05, 4.08879e-07),
    18: (0.927471, -0.000645963, -3.45782e-05),
}  # fmt: skip


def rows(d5, d10, d17, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (32.817, 0.65, 1.80518),  # 1
        (13.418, 4.3, 1.60311),
        (-57.282, 0.15, None),
        (10.62, 2.25, 1.6968),
        (28.223, d5, None),  # 5
        (28.223, 0.5, 1.7725),
        (3.467, 1.75, None),
        (-4.893, 0.55, 1.66547),
        (4.405, 1.55, 1.80518),
        (INF, d10, None),  # 10
        (INF, 0.84, None),
        (6.489, 2.9, 1.60602),
        (-11.66, 0.1, None),
        (11.866, 1.4, 1.60602),
        (-14.736, 0.15, None),  # 15
        (-149.337, 0.5, 1.84666),
        (5.708, d17, None),
        (6.773, 2.0, 1.5145),
        (-62.784, d19, None),
        (INF, 3.6, 1.51633),  # 20
        (INF, 1.207249, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6441968B1/example-8")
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
