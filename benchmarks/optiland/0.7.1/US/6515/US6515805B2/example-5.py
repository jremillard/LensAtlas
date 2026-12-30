"""Zoom lens, 4 elements, 2.1 to 4.1 mm, f/3.26 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.11  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (5.712, 0.757, 0.8841454),
    2: (2.892, 1.217, 0.9058678),
    3: (1.418, 1.675, 0.9288832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0057609, -0.00031656, -0.00011109, 8.596e-06),
    2: (0.0, 0.010958, 0.00069338, -0.0011295, 0.0),
    4: (0.0, 0.00013736, -0.0079399, 0.011403, 0.0003198),
    6: (0.0, 0.054167, 0.015475, -0.0020373, 0.019488),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (8.554, 0.8, 1.522),  # 1
        (2.283, d2, None),
        (INF, 1.0, None),
        (2.248, 1.923, 1.84839),
        (-1.508, 1.0, 1.84666),  # 5
        (6.295, d6, None),
        (INF, 1.0, 1.5168),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515805B2/example-5")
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
