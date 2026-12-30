"""Projection zoom lens, 14 elements, 13.8 to 20.5 mm, f/2.55 to 3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.69  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (6.24, 11.23, 7.68, 0.97, 32.077),
    2: (8.79, 4.26, 5.53, 1.58, 37.998),
    3: (9.13, 0.8, 1.8, 2.21, 44.138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 8.5185e-05, -1.6323e-07, 2.3812e-10, 7.1995e-16, -4.4456e-16, 5.6391e-19, -1.3912e-22),
    4: (0.0, 7.9789e-05, -7.4696e-08, -1.2153e-10, 6.697e-13, 8.6234e-16, -5.144e-18, 6.1909e-21),
    27: (0.0, 2.1623e-05, 8.7304e-09, 2.1191e-10, -2.5309e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (46.867, 2.0, 1.7552),  # 1
        (30.251, 5.52, None),
        (-36.475, 4.27, 1.53159),
        (-57.69, 6.22, None),
        (344.426, 2.0, 1.84666),  # 5
        (31.478, d6, None),
        (67.766, 6.71, 1.78472),
        (-51.452, 1.16, None),
        (-141.511, 1.5, 1.497),
        (19.824, 7.19, None),  # 10
        (-36.834, 6.0, 1.6727),
        (-17.103, 1.8, 1.7725),
        (-69.964, d13, None),
        (124.592, 6.0, 1.72),
        (-124.592, d15, None),  # 15
        (30.372, 3.78, 1.6935),
        (79.326, 10.94, None),
        (18.479, 4.64, 1.497),
        (-221.173, 0.3, None),
        (INF, d20, None),  # 20
        (132.941, 1.5, 1.834),
        (11.072, 4.89, 1.48749),
        (-112.557, 2.54, None),
        (-15.967, 1.75, 1.8061),
        (-34.153, 0.61, None),  # 25
        (80.48, 4.54, 1.48749),
        (-18.048, d27, None),
        (INF, 1.0, 1.5168),
        (INF, 0.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10451857B2/example-9")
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
