"""Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.68 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (21.219, 3.0, 10.444739),
    2: (10.056, 8.546, 10.443566),
    3: (3.5, 17.985, 10.430904),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00013182, 3.056e-07, 2.1859e-08, -3.6833e-10, 2.7186e-12),
    10: (0.0, -0.0016031, -7.7021e-05, -1.5952e-06, 1.5892e-07, 4.3611e-09),
    11: (0.0, -0.00058651, -5.4302e-05, 2.3793e-06, -1.9977e-07, 1.669e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (46.783, 1.62, 1.76743),  # 1
        (5.977, 2.9, None),
        (8.241, 2.28, 1.80518),
        (11.19, d4, None),
        (INF, 1.5, None),  # 5
        (6.65, 2.965, 1.48749),
        (-105.715, 1.853, None),
        (-31.543, 1.716, 1.84506),
        (43.219, 0.668, None),
        (-193.216, 2.329, 1.51823),  # 10
        (-11.74, d11, None),
        (INF, 4.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-9")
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
