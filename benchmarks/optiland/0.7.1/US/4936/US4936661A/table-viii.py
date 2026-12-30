"""Zoom lens with short back focus, 8 elements, 35 to 127.6 mm, f/4.2 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d13
    1: (10.65, 12.15, 8.2),
    2: (4.89, 9.62, 17.2),
    3: (0.45, 5.88, 40.0),
    4: (0.18, 2.92, 72.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (0.0, 4.3696e-05, 4.7824e-08, 1.814e-09, -4.7808e-12, -7.6286e-14, 6.8711e-16),
    9: (0.0, 4.7512e-05, -8.3431e-08, 1.1979e-08, -1.8275e-10, 1.503e-12, -3.3165e-15),
}  # fmt: skip


def rows(d3, d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (12163.8, 3.5, 1.5967),  # 1
        (-31.182, 1.18, 1.7762),
        (67.051, d3, None),
        (20.026, 3.5, 1.6425),
        (80.382, 0.4, None),  # 5
        (66.167, 1.27, 1.855),
        (30.308, 11.96, 1.4891),
        (-19.051, d8, None),
        (-123.134, 2.73, 1.7444),
        (-189.053, 4.99, 1.855),  # 10
        (-45.867, 3.21, None),
        (-10.906, 1.0, 1.7762),
        (-46.31, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4936661A/table-viii")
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
