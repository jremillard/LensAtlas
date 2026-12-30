"""Zoom lens, 11 elements, 28.67 to 101.27 mm, f/4 to 8.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d14, d20
    1: (1.53, 12.63, 3.34, 2.46, 13.06, 6.936131),
    2: (1.39, 8.7, 6.09, 4.54, 4.06, 32.20417),
    3: (3.05, 0.8, 8.23, 6.34, 0.79, 64.54699),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.18575, -2.16198e-05, -1.03282e-08, -3.75551e-09),
    14: (-2.87992, -7.67224e-05, 1.92183e-07, -5.25309e-10),
}  # fmt: skip


def rows(d2, d4, d9, d11, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (63.941, 2.4, 1.84666),  # 1
        (-448.376, d2, None),
        (-73.061, 1.2, 1.6968),
        (25.948, d4, None),
        (14.694, 0.9, 1.84668),  # 5
        (12.457, 3.5, 1.48749),
        (-30.104, 0.9, 1.84666),
        (-36.674, 1.0, None),
        (INF, d9, None),
        (-20.078, 1.67, 1.7552),  # 10
        (-229.674, d11, None),
        (-492.615, 1.1, 1.84666),
        (53.475, 4.8, 1.8044),
        (-15.75, d14, None),
        (-23.941, 2.2, 1.80518),  # 15
        (-18.391, 1.03, None),
        (-23.056, 1.3, 1.6968),
        (-31.324, 2.06, None),
        (-20.656, 1.4, 1.7725),
        (865.263, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-53")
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
