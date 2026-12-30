"""Zoom lens, 6 elements, 8.71 to 24.39 mm, f/2.89 to 4.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.44  # no value depends on it

POSITIONS = {  # d4, d13, d15
    1: (22.46, 2.0, 1.514251),
    2: (2.38, 14.63, 1.506121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.00811e-05, -6.72477e-07, 1.71088e-08, -1.21153e-10),
    8: (-0.26256, -6.61141e-06, 8.35925e-07, -9.13114e-09, -9.29535e-11),
    9: (0.0011, 0.000202535, -3.42307e-07, 4.36413e-09, 7.26187e-12),
    12: (0.10663, 4.93598e-06, 1.22683e-06, -6.48252e-09, -1.04199e-10),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (255.812, 1.5, 1.8061),  # 1
        (8.466, 2.78, None),
        (11.891, 2.12, 1.84665),
        (20.532, d4, None),
        (INF, 0.8, None),  # 5
        (13.892, 2.31, 1.48749),
        (-29.094, 0.15, None),
        (7.485, 2.64, 1.497),
        (110.925, 2.54, None),
        (15.877, 0.8, 1.84665),  # 10
        (5.132, 6.93, None),
        (12.96, 1.98, 1.68893),
        (32.723, d13, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6611386B2/embodiment-1")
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
print(json.dumps(out))
