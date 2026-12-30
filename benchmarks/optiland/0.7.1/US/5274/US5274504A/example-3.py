"""Zoom lens, 3 elements, 36.2 to 67.7 mm, f/4.63 to 8.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d6, d8
    1: (3.16, 1.0, 26.96, 4.451156),
    2: (3.58, 7.57, 12.84, 20.03321),
    3: (3.73, 8.18, 8.28, 35.53919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000119, -9.71e-07, -1.28e-08, 0.0),
    5: (0.0, -3.74e-05, -2.4e-07, 2.72e-09, -7.32e-11),
    7: (0.0, -3.65e-06, 8.59e-08, 4.22e-10, 3.09e-12),
}  # fmt: skip


def rows(d2, d5, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (29.7, 1.8, 1.80518),  # 1
        (18.01, d2, None),
        (INF, 1.0, None),
        (276.31, 4.0, 1.49831),
        (-11.26, d5, None),  # 5
        (INF, d6, None),
        (-14.5, 1.7, 1.6968),
        (-54.09, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5274504A/example-3")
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
