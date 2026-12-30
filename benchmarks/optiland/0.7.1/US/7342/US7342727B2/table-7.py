"""Zoom lens, 7 elements, 8.11 to 23.38 mm, f/2.84 to 5.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (17.017, 6.608, 3.367, 1.35367),
    2: (7.201, 13.158, 2.597, 1.31811),
    3: (1.22, 22.63, 1.6, 1.29251),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.90135e-05, -8.28844e-07, 4.75428e-08, -4.62761e-10),
    4: (0.0, -0.000182056, -3.65764e-06, 1.11552e-07, -1.99236e-09),
    8: (0.0, -0.000369117, -1.51621e-07, -7.13651e-07, 1.89645e-08),
    9: (0.0, 9.8586e-05, 6.97875e-06, -1.19062e-06, 4.96804e-08),
    13: (0.0, 3.73094e-05, -5.60406e-06, 9.99786e-09, 1.94835e-09),
    14: (0.0, 0.000264375, -1.58033e-05, 3.02607e-07, -1.30693e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (354.049, 1.0, 1.7859),  # 1
        (33.114, 1.25, None),
        (39.66, 1.12, 1.80611),
        (7.875, 1.62, None),
        (12.009, 2.105, 1.80518),  # 5
        (47.636, d6, None),
        (INF, 0.7, None),
        (6.629, 1.904, 1.6935),
        (-56.284, 0.1, None),
        (13.13, 1.8, 1.835),  # 10
        (-17.27, 0.45, 1.71736),
        (4.436, d12, None),
        (24.017, 2.0, 1.58313),
        (-24.458, d14, None),
        (INF, 0.44, 1.44524),  # 15
        (INF, 0.9, None),
        (INF, 0.5, 1.56883),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7342727B2/table-7")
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
