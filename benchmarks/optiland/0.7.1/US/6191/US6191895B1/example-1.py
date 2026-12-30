"""Zoom lens for video cameras, 10 elements, 5.1 to 48.7 mm, f/2.51 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19
    1: (0.5, 9.79, 5.48, 4.436798),
    2: (11.79, 4.1, 5.88, 9.109198),
    3: (20.23, 0.5, 6.95, 12.60344),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 0.000335912, -4.28882e-06, 3.21401e-07, -1.00459e-08, 1.60788e-10),
    12: (0.0, -0.000431487, -5.81698e-06, -2.77738e-07, -1.56834e-08, -1.14364e-10),
    13: (0.0, 0.000457854, -3.77256e-06, -1.65743e-07, -1.25149e-08, -2.98557e-10),
    18: (0.0, -0.00237217, -0.000113408, 3.9158e-06, -7.54419e-07, 1.09256e-08),
    19: (0.0, -0.00185727, -2.32142e-05, -3.49611e-06, 3.43249e-07, -1.40106e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (43.485, 0.6, 1.846786),  # 1
        (25.18, 2.67, 1.603339),
        (-240.738, 0.1, None),
        (22.073, 1.88, 1.48749),
        (64.949, d5, None),  # 5
        (38.754, 0.6, 1.48749),
        (5.348, 4.28, None),
        (-5.604, 0.6, 1.7545),
        (12.082, 1.08, 1.82357),
        (-26.998, d10, None),  # 10
        (INF, 0.1, None),
        (5.671, 1.63, 1.67876),
        (-39.435, 0.59, None),
        (21.973, 0.6, 1.848145),
        (4.727, 0.16, None),  # 15
        (5.089, 1.78, 1.48749),
        (-13.897, d17, None),
        (-27.403, 2.0, 1.686987),
        (-26.152, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191895B1/example-1")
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
