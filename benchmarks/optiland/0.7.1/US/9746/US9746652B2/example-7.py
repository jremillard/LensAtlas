"""Projection zoom lens, 14 elements, 12.8 to 16.6 mm, f/2.56 to 3.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 0.64  # no value depends on it

POSITIONS = {  # d9, d16, d18, d23, d30, d32
    1: (4.86, 5.68, 6.02, 0.87, 33.23, 0.1114417),
    2: (5.69, 2.85, 4.28, 1.36, 36.49, 0.07398972),
    3: (5.9, 0.88, 0.91, 1.76, 41.2, -0.1747776),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.77e-05, -1.7991e-07, 2.6477e-10, 2.8644e-14, -4.9544e-16, 4.482e-19, -7.2229e-23),
    4: (0.0, 6.2423e-05, -9.2766e-08, -1.1805e-10, 6.02e-13, 9.3768e-16, -5.0296e-18, 4.6836e-21),
    29: (0.0, 6.3345e-06, 6.0431e-08, 1.4554e-09, -6.1156e-12, 0.0, 0.0, 0.0),
    30: (0.0, 1.8106e-05, 7.6636e-08, 8.1885e-10, -3.5099e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d16, d18, d23, d30, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (87.318, 2.3, 1.804),  # 1
        (35.166, 9.0, None),
        (-29.857, 5.11, 1.53111),
        (-43.936, 7.28, None),
        (INF, 0.0, None),  # 5
        (INF, 46.0, 1.5168),
        (INF, 0.0, None),
        (INF, 1.6, 1.92286),
        (62.673, d9, None),
        (-117.557, 5.94, 1.8061),  # 10
        (-30.178, 2.67, None),
        (-43.798, 1.83, 1.43875),
        (19.821, 4.86, None),
        (367.02, 7.45, 1.64769),
        (-16.836, 1.97, 1.7725),  # 15
        (-1085.642, d16, None),
        (45.214, 4.68, 1.72),
        (253.464, d18, None),
        (31.344, 4.03, 1.697),
        (99.348, 9.56, None),  # 20
        (17.069, 5.34, 1.497),
        (-681.383, 0.31, None),
        (INF, d23, None),
        (86.8, 1.61, 1.834),
        (9.856, 5.4, 1.48749),  # 25
        (-143.157, 2.98, None),
        (-13.587, 1.62, 1.8),
        (-23.163, 0.68, None),
        (-340.235, 4.53, 1.48749),
        (-16.779, d30, None),  # 30
        (INF, 1.0, 1.5168),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746652B2/example-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
