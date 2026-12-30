"""Projection lens, 13 elements, focal length 1, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d26
    1: (0.3569, -0.001728672),
    2: (0.3307, -0.003944676),
    3: (0.3145, -0.005887966),
    4: (0.3007, -0.007268312),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    1: (0.0, 0.017853, 0.012268, -0.0026634, -0.00030901, 0.0001771, -1.2011e-05, -1.9649e-06, 1.8421e-07, 1.6701e-08),
    2: (-4.0091, 0.017379, 0.0089201, -0.002242, -5.6856e-05, 1.1109e-05, -1.3933e-06, 2.749e-06, -6.3434e-08, -6.7966e-08),
    16: (0.0, 0.0, 0.017505, 0.0, 0.0010052, 0.0, -0.00071189, 0.0, 0.00045017, 0.0),
    17: (0.0, 0.0, 0.017941, 0.0, 0.0005141, 0.0, -0.00073609, 0.0, 0.00032936, 0.0),
}  # fmt: skip


def rows(d2, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (-5.1859, 0.8738, 1.491),  # 1
        (-7.7554, d2, None),
        (8.839, 0.2996, 1.80518),
        (3.3607, 2.3917, None),
        (-15.5949, 0.2497, 1.6779),  # 5
        (2.7925, 1.6777, 1.62004),
        (-2.7925, 0.2497, 1.804),
        (11.413, 6.7725, None),
        (INF, 1.2857, None),
        (INF, 1.2424, None),  # 10
        (3.2018, 0.4656, 1.84666),
        (17.138, 0.9549, None),
        (-6.2251, 0.1623, 1.804),
        (2.2228, 1.2433, 1.497),
        (-2.9177, 0.035, None),  # 15
        (-4.4133, 0.3595, 1.491),
        (-11.2617, 0.03, None),
        (7.7554, 1.1272, 1.497),
        (-1.981, 0.1685, 1.834),
        (3.9519, 1.1185, 1.51633),  # 20
        (-4.6998, 0.0512, None),
        (10.5265, 1.2645, 1.497),
        (-3.361, 3.2855, None),
        (INF, 1.4979, 1.835),
        (INF, 3.5326, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7355799B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
