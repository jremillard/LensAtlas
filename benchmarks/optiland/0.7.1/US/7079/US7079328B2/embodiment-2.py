"""Zoom lens, 9 elements, 5.6 to 16.8 mm, f/2.8 to 5.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (11.2349, 2.8963, 2.2103),
    2: (5.5422, 3.837, 6.9622),
    3: (0.1, 8.5123, 7.729),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00049528, -2.4701e-06, 2.311e-08),
    3: (0.0, -0.00021296, -4.2742e-07, 2.9407e-08),
    8: (0.0, -0.00058394, -4.0436e-06, -3.7473e-07),
    18: (0.0, 0.00095204, -1.6085e-05, 2.5809e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-10.41, 11.0, 1.5091),  # 1
        (INF, 0.67, None),
        (-10.88, 1.0, 1.6204),
        (23.19, 1.9, None),
        (29.47, 1.37, 1.7552),  # 5
        (-52.76, d6, None),
        (INF, 0.0, None),
        (30.73, 1.37, 1.7),
        (-20.07, 0.1, None),
        (11.11, 3.54, 1.4875),  # 10
        (-8.53, 0.1, None),
        (15.11, 1.53, 1.6204),
        (-18.43, 1.0, 1.7408),
        (5.27, d14, None),
        (14.03, 1.1, 1.744),  # 15
        (5.36, d16, None),
        (21.09, 2.1, 1.575),
        (-7.31, 0.1, None),
        (INF, 1.2, 1.5163),
        (INF, 1.34, 1.5477),  # 20
        (INF, 0.3, None),
        (INF, 0.75, 1.5163),
        (INF, 1.19, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079328B2/embodiment-2")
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
