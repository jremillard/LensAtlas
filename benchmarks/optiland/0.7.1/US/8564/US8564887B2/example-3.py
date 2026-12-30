"""Zoom lens, 8 elements, 2.7 to 8.06 mm, f/1.1 to 1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.13  # no value depends on it

POSITIONS = {  # d6, d7, d15, d17, d19
    1: (34.92, 7.27, 3.35, 2.8, 1.19486),
    2: (11.61, 4.23, 3.03, 6.16, 1.18592),
    3: (5.69, 1.2, 2.71, 9.51, 1.18171),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-3.50735, -1.89089e-05, -1.80705e-08, -7.12567e-09, -5.16441e-11),
    9: (0.0, 0.000105137, 4.12833e-07, -8.15268e-09, 0.0),
}  # fmt: skip


def rows(d6, d7, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (36.808, 1.5, 1.883),  # 1
        (10.784, 7.07, None),
        (-35.099, 1.01, 1.60311),
        (16.306, 3.29, None),
        (25.994, 2.0, 1.94595),  # 5
        (69.028, d6, None),
        (INF, d7, None),
        (21.089, 2.88, 1.6935),
        (-86.231, 0.23, None),
        (16.497, 4.38, 1.497),  # 10
        (-24.264, 0.4, None),
        (65.251, 2.31, 1.48749),
        (-22.793, 0.2, None),
        (17.198, 0.9, 1.94595),
        (7.274, d15, None),  # 15
        (23.266, 2.22, 1.8061),
        (829.165, d17, None),
        (INF, 2.0, 1.544),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8564887B2/example-3")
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
