"""Zoom lens, 7 elements, 8.1 to 23.55 mm, f/1.86 to 3.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.41  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13
    1: (19.16, 3.97, 2.16, 1.8),
    2: (11.95, 4.97, 4.03, 0.81),
    3: (0.5, 12.74, 6.9, 0.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.000406059, -6.07979e-06, 5.43296e-08, 3.25528e-11, -2.48489e-12, -2.01707e-15),
    3: (0.0, 0.000168867, -1.1276e-06, -1.24654e-07, 4.77759e-09, -6.82004e-11, 3.36755e-13),
    4: (0.172, -0.000143531, 2.42963e-07, -8.81758e-08, 2.81587e-09, 0.0, 0.0),
    5: (0.0, -2.60495e-05, 7.62112e-07, -2.59097e-09, 1.04283e-09, 0.0, 0.0),
    9: (0.0, 0.000221869, -5.83726e-06, 2.76274e-07, -1.82983e-08, 0.0, 0.0),
    10: (0.0, -0.000533927, 1.39916e-05, -1.37267e-07, 4.11809e-09, 0.0, 0.0),
    11: (0.0, -0.000520824, 1.11823e-05, -1.36807e-07, 3.68016e-09, 0.0, 0.0),
    12: (0.0, -0.0012248, 4.02065e-05, -1.24733e-06, 1.99247e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-13.852, 0.9, 1.497),  # 1
        (24.684, 1.59, 1.83918),
        (43.897, d3, None),
        (10.521, 1.82, 1.6935),
        (-77.251, 0.8, None),  # 5
        (INF, 0.0, None),
        (6.907, 2.53, 1.883),
        (87.359, 0.59, 1.83918),
        (4.354, d9, None),
        (-30.574, 1.99, 1.8061),  # 10
        (-12.104, d11, None),
        (40.0, 0.8, 1.52542),
        (-73.398, d13, None),
        (INF, 0.74, 1.54771),
        (INF, 0.5, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, 0.51, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-11")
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
