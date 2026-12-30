"""Zoom lens, 9 elements, 3.65 to 29.2 mm, f/1.8 to 2.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d11, d15, d17, d21
    1: (0.5, 14.312, 6.89, 1.85, 2.177, 1.00011),
    2: (9.122, 5.69, 5.124, 1.738, 4.055, 0.999889),
    3: (13.812, 1.0, 1.0, 3.028, 6.889, 0.99814),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00057161, 1.3706e-05, -1.5716e-06, 0.0),
    12: (0.0, -0.00078389, -1.3233e-05, 1.361e-07, -2.8642e-08),
    13: (0.0, 0.00038932, -3.1639e-06, 3.8301e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d11, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (26.4187, 1.0, 1.80518),  # 1
        (17.1112, 4.4302, 1.60311),
        (109.0965, 0.15, None),
        (17.9502, 2.129, 1.58913),
        (47.6496, d5, None),  # 5
        (47.5915, 0.7, 1.6968),
        (4.2407, 2.4114, None),
        (-32.931, 0.7, 1.60311),
        (13.4892, 1.96, 1.80518),
        (108.5932, d10, None),  # 10
        (INF, d11, None),
        (5.1939, 2.9144, 1.58913),
        (-19.8462, 0.1333, None),
        (13.7521, 0.8978, 1.80518),
        (4.6304, d15, None),  # 15
        (11.3044, 1.9, 1.58913),
        (-20.2531, d17, None),
        (INF, 4.5, 1.51633),
        (INF, 1.0, None),
        (INF, 1.0, 1.48749),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418646A/embodiment-3")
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
