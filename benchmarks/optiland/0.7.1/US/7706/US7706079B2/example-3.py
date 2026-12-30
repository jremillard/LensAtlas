"""Zoom projection lens, 11 elements, 16.11 to 19.33 mm, f/1.58 to 1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d5, d9, d12, d19, d23
    1: (10.34, 9.63, 17.66, 0.58, -0.1844422),
    2: (8.56, 0.84, 21.92, 6.89, -0.2674941),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 0.00010483666, -3.5528325e-05, 2.2543538e-06, -9.459615e-08, -3.2670138e-09, 9.3746653e-11, 9.9055951e-12, 1.4982866e-13, -2.001043e-14, -2.0892666e-15, -7.8329282e-17, 5.143097e-18, 7.7317898e-19, -3.5639788e-20),
    13: (0.0, -5.359958e-06, 0.00020243816, -4.2174867e-06, -8.9207677e-07, -5.4129309e-08, 1.3515933e-10, 1.959032e-10, 3.9350556e-11, 3.5025992e-12, 3.5647273e-14, -3.5937288e-14, -6.3457578e-15, -3.9792834e-16, 9.2239928e-17),
    14: (0.0, 0.0, 0.00021986913, 0.0, -1.2950452e-06, -2.8902678e-08, 1.8075289e-09, 2.6340159e-10, 1.4587862e-11, 8.0499326e-14, -1.2339364e-13, -1.2906191e-14, -6.0736038e-16, 4.2881279e-17, 1.3436385e-17),
}  # fmt: skip


def rows(d5, d9, d12, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (60.312, 1.8, 1.7725),  # 1
        (22.846, 0.14, 1.52771),
        (19.609, 10.62, None),
        (-153.476, 1.6, 1.6516),
        (39.032, d5, None),  # 5
        (INF, 2.84, 1.84666),
        (-112.135, 0.2, None),
        (42.317, 3.82, 1.8061),
        (143.308, d9, None),
        (51.027, 5.03, 1.7725),  # 10
        (-67.851, 1.3, 1.84666),
        (-174.088, d12, None),
        (-35.023, 1.5, 1.80348),
        (-93.034, 3.41, None),
        (-19.613, 1.2, 1.84666),  # 15
        (76.956, 5.43, 1.60311),
        (-26.981, 0.2, None),
        (-345.384, 7.43, 1.6516),
        (-21.847, d19, None),
        (58.873, 5.72, 1.72),  # 20
        (-93.957, 7.4, None),
        (INF, 29.5, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7706079B2/example-3")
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
print(json.dumps(out))
