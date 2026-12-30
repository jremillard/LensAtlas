"""Zoom lens, 6 elements, 6.447 to 18.553 mm, f/2.99 to 5.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (13.53, 5.5, 1.67),
    2: (6.29, 10.43, 1.0),
    3: (1.5, 17.27, 1.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.14, -0.000153377, -4.69559e-06, -3.81572e-07, 1.21558e-08),
    4: (0.0, -0.000383875, -1.32313e-05, 1.05382e-07, -1.33184e-09),
    6: (-222.219, -0.00044647, -0.000156452, 4.01062e-06, 0.0),
    7: (2.239, -0.000275746, -6.35509e-05, 2.00725e-06, 0.0),
    12: (-1.266, 0.000146615, -1.81005e-06, -4.95228e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (300.05, 0.9, 1.804),  # 1
        (6.45, 1.8, None),
        (15.428, 2.0, 1.82114),
        (90.475, d4, None),
        (INF, 0.0, None),  # 5
        (31.5, 1.8, 1.48749),
        (-8.912, 0.2, None),
        (5.451, 2.51, 1.6779),
        (-8.486, 0.8, 1.5927),
        (3.36, d10, None),  # 10
        (221.891, 2.3, 1.52542),
        (-10.272, d12, None),
        (INF, 0.96, 1.54771),
        (INF, 0.8, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.76, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7339749B2/example-6")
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
