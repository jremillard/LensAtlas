"""Zoom lens, 12 elements, 1 to 10 mm, f/1.65. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d20, d25
    1: (0.22, 5.22, 3.89, 0.77, 0.788759),
    2: (3.17, 2.03, 2.73, 2.16, 0.789844),
    3: (5.14, 0.29, 3.89, 0.77, 0.794983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.06822, 0.0001348, 1.975e-05, 7.452e-05, -4.393e-05),
}  # fmt: skip


def rows(d5, d10, d15, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (16.764, 0.365, 1.80518),  # 1
        (6.729, 1.5, 1.60311),
        (-27.65, 0.038, None),
        (6.196, 0.73, 1.713),
        (18.529, d5, None),  # 5
        (8.884, 0.173, 1.883),
        (1.979, 0.923, None),
        (-2.438, 0.173, 1.6968),
        (2.653, 0.576, 1.84666),
        (-22.105, d10, None),  # 10
        (100.867, 0.134, 1.60311),
        (2.619, 0.769, None),
        (INF, 0.288, None),
        (5.736, 0.769, 1.60342),
        (-7.212, d15, None),  # 15
        (14.834, 0.653, 1.51633),
        (-7.247, 0.028, None),
        (8.312, 0.173, 1.80518),
        (3.021, 1.153, 1.48749),
        (-6.831, d20, None),  # 20
        (4.127, 0.5, 1.48749),
        (8.802, 0.769, None),
        (INF, 0.48, 1.51633),
        (INF, 3.846, 1.60342),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5530592A/example-14")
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
