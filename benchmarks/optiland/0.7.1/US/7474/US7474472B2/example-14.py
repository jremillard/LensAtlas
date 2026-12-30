"""Zoom lens, 7 elements, 8.14 to 23.45 mm, f/1.86 to 3.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d12, d14
    1: (20.49, 4.12, 1.11, 3.67),
    2: (6.87, 3.63, 7.4, 1.8),
    3: (5.23, 17.92, 5.08, 0.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.134, 2.47196e-07, 2.34297e-07, 0.0, 0.0),
    2: (-1.454, 1.35646e-05, -1.44746e-07, 6.88829e-09, 0.0),
    3: (-0.093, 3.65504e-05, -1.10311e-07, -4.25458e-08, 2.18338e-10),
    4: (-18.402, 3.23935e-05, -6.55955e-07, -3.93067e-08, 4.20213e-10),
    7: (0.004, 0.000146877, 8.79444e-06, 1.86813e-07, 8.06203e-09),
    11: (-12.098, -0.00013766, 1.15212e-06, -2.15963e-07, 0.0),
    12: (-0.296, -5.40491e-05, -2.16122e-06, -3.79109e-08, -2.42168e-09),
    13: (-5.302, -0.000355522, 2.30162e-05, 0.0, 0.0),
    14: (0.0, 0.0, 2.63358e-05, 1.38995e-08, 0.0),
}  # fmt: skip


def rows(d2, d8, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-28.621, 0.9, 1.43875),  # 1
        (13.27, d2, None),
        (18.91, 1.83, 1.76802),
        (-52.548, 0.1, None),
        (7.084, 2.9, 1.883),  # 5
        (27.98, 0.55, 1.83918),
        (5.338, 1.72, None),
        (INF, d8, None),
        (-7.79, 0.8, 1.92286),
        (-11.396, 0.15, None),  # 10
        (60.657, 2.34, 1.76802),
        (-11.972, d12, None),
        (-26.874, 1.0, 1.6935),
        (-17.612, d14, None),
        (INF, 0.74, 1.54771),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.3, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-14")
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
