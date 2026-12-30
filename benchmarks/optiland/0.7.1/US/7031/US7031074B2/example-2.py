"""Zoom lens, 12 elements, 5.8 to 17.3 mm, f/2.89 to 4.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d11, d19, d23
    1: (1.2, 14.94, 7.68, 2.0, 1.151258),
    2: (8.17, 7.97, 1.71, 8.01, 1.066282),
    3: (15.14, 1.0, 1.0, 6.61, 3.218658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000110558, -1.0197e-06, 7.9349e-09, -3.49749e-11),
    12: (0.0, -7.70888e-05, 2.55732e-07, -7.9445e-10, -6.13339e-11),
    20: (0.0, -1.76923e-05, 3.83822e-07, -8.16788e-09, 1.40087e-10),
}  # fmt: skip


def rows(d5, d10, d11, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (120.0, 1.4, 1.84666),  # 1
        (47.947, 4.0, 1.7725),
        (777.8, 0.1, None),
        (38.0, 3.13, 1.744),
        (157.162, d5, None),  # 5
        (-107.942, 1.0, 1.7495),
        (7.565, 4.95, None),
        (-11.99, 1.4, 1.48749),
        (13.998, 4.38, 1.7495),
        (-25.914, d10, None),  # 10
        (INF, d11, None),
        (10.269, 3.34, 1.7495),
        (-85.882, 0.1, None),
        (22.337, 0.8, 1.69895),
        (8.1, 5.64, 1.5168),  # 15
        (-7.056, 0.8, 1.7552),
        (9.105, 0.71, None),
        (22.991, 2.35, 1.62041),
        (-22.34, d19, None),
        (17.024, 2.53, 1.744),  # 20
        (-58.471, 3.16, None),
        (INF, 3.26, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7031074B2/example-2")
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
