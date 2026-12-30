"""Zoom lens, 23 elements, 11 to 440 mm, f/2.1 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26
EPD = 0.55  # no value depends on it

POSITIONS = {  # d10, d16, d18, d21, d25
    1: (0.5, 3.44, 130.73, 18.04, 5.61),
    2: (108.67, 7.3, 2.99, 37.57, 1.79),
    3: (118.69, 4.5, 14.3, 17.39, 3.44),
    4: (121.55, 3.18, 27.41, 1.8, 4.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (11.0614, -1.04495e-07, 1.49273e-09, -2.78561e-12),
}  # fmt: skip


def rows(d10, d16, d18, d21, d25):
    """Surfaces 1 to 45: radius, thickness, index."""
    return [
        (957.775, 3.0, 1.8061),  # 1
        (162.368, 1.23, None),
        (166.431, 13.56, 1.43387),
        (-512.273, 11.01, None),
        (168.959, 10.13, 1.43387),  # 5
        (1495.081, 0.2, None),
        (154.612, 11.65, 1.43387),
        (38839.726, 0.2, None),
        (122.556, 7.02, 1.43387),
        (225.674, d10, None),  # 10
        (88.441, 1.0, 1.8515),
        (24.699, 7.72, None),
        (-51.946, 0.9, 1.816),
        (72.344, 0.7, None),
        (49.97, 6.54, 1.8081),  # 15
        (-55.423, d16, None),
        (-36.505, 1.1, 1.816),
        (-195.032, d18, None),
        (-67.953, 1.3, 1.7725),
        (99.252, 3.21, 1.84666),  # 20
        (-2050.578, d21, None),
        (-396.308, 4.27, 1.60738),
        (-71.051, 0.15, None),
        (148.116, 4.32, 1.51823),
        (-208.979, d25, None),  # 25
        (INF, 1.0, None),
        (46.637, 8.82, 1.48749),
        (-94.064, 1.5, 1.834),
        (-259.814, 0.15, None),
        (34.514, 7.64, 1.48749),  # 30
        (-361.353, 1.5, 1.883),
        (30.145, 50.0, None),
        (INF, 5.14, 1.57501),
        (-45.674, 0.2, None),
        (68.946, 1.2, 1.816),  # 35
        (24.087, 7.8, 1.51742),
        (-89.159, 0.2, None),
        (30.821, 5.69, 1.497),
        (-109.662, 1.2, 1.883),
        (37.479, 1.0, None),  # 40
        (20.136, 2.86, 1.51633),
        (23.282, 3.8, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.5168),
        (INF, 8.9, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10670845B2/embodiment-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
