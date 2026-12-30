"""Zoom lens, 7 elements, 3.7 to 11 mm, f/2.8 to 4.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.278, 3.38, 3.236, 1.225993),
    2: (4.711, 7.938, 2.639, 1.268596),
    3: (1.5, 15.835, 0.562, 1.171269),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.8053, 0.001162, 9.5462e-06, 2.0237e-06, -2.884e-08, 0.0),
    6: (-204.29, -0.00083358, -0.00031617, -1.2511e-05, 1.5435e-05, -3.546e-06),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.705, 0.8, 1.77377),  # 1
        (3.391, 1.322, None),
        (5.368, 1.754, 1.84666),
        (8.849, d4, None),
        (INF, 0.1, None),  # 5
        (25.241, 0.8, 1.48749),
        (3.517, 1.317, 1.8061),
        (-108.976, 0.902, 1.84666),
        (5.054, 0.38, None),
        (7.436, 1.683, 1.48749),  # 10
        (-4.738, d11, None),
        (10.056, 1.148, 1.618),
        (59.062, d13, None),
        (INF, 1.7, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900947B2/example-1")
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
