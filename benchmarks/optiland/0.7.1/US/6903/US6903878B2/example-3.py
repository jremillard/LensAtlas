"""Zoom lens, 8 elements, 1 to 2 mm, f/2.83 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15, d17
    1: (1.12, 0.63, 0.98, 0.41, 0.1546568),
    2: (0.48, 0.34, 1.51, 0.48, 0.1582442),
    3: (0.32, 0.02, 2.09, 0.57, 0.1414719),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.152672, -0.0234195, -0.174716, -0.170037),
    8: (0.0, -0.106474, -0.100932, 0.0, 0.0),
    14: (0.0, -0.0719291, 0.0565792, -0.0816574, 0.025109),
}  # fmt: skip


def rows(d6, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (7.626, 0.21, 1.6747),  # 1
        (0.889, 0.19, None),
        (3.001, 0.1, 1.72825),
        (1.283, 0.16, None),
        (1.459, 0.24, 1.84666),  # 5
        (5.162, d6, None),
        (INF, d7, None),
        (0.919, 0.38, 1.6935),
        (-2.044, 0.08, 1.517417),
        (0.774, 0.22, None),  # 10
        (3.028, 0.08, 1.84666),
        (0.901, 0.35, 1.772499),
        (-4.89, d13, None),
        (2.376, 0.25, 1.58313),
        (-29.221, d15, None),  # 15
        (INF, 0.48, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6903878B2/example-3")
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
