"""Zoom projection lens, 13 elements, 15.94 to 30.72 mm, f/2.29 to 3.21. Optiland 0.7.1.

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

POSITIONS = {  # d2, d9, d12, d23, d25
    1: (0.89, 2.44, 24.45, 34.0, 0.5006385),
    2: (5.6, 2.22, 11.42, 42.54, 0.4749332),
    3: (3.11, 2.12, 0.79, 55.76, 0.4622231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.984074, 3.59269e-05, -1.00683e-07, 1.34019e-09, -8.31337e-12, 2.70068e-14),
    18: (-0.0338644, 2.52021e-05, 1.42373e-08, -3.00217e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (171.995, 2.2, 1.48749),  # 1
        (-286.169, d2, None),
        (84.684, 2.0, 1.8061),
        (14.77, 7.45, None),
        (-21.609, 1.5, 1.8042),  # 5
        (399.999, 3.15, 1.80518),
        (-23.096, 1.6, None),
        (-13.365, 1.4, 1.8061),
        (-23.388, d9, None),
        (165.654, 4.49, 1.59551),  # 10
        (-16.689, 1.2, 1.8061),
        (-34.878, d12, None),
        (23.629, 5.87, 1.497),
        (-51.401, 3.26, None),
        (155.893, 2.0, 1.48749),  # 15
        (-234.303, 1.61, None),
        (-28.52, 2.0, 1.80139),
        (-75.991, 5.58, None),
        (-116.706, 4.44, 1.56732),
        (-24.06, 0.2, None),  # 20
        (400.0, 1.4, 1.801),
        (19.306, 7.53, 1.497),
        (-39.014, d23, None),
        (INF, 3.0, 1.48745),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7495841B2/table-4")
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
