"""Zoom lens, 11 elements, 7.28 to 34.8 mm, f/2.8 to 3.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16, d19
    1: (1.2, 25.04, 1.0, 2.95, 2.28),
    2: (17.92, 10.3, 1.88, 4.75, 5.52),
    3: (38.62, 2.45, 4.67, 6.2, 4.02),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -9.58801e-05, -4.4997e-07, 3.9871e-09),
    17: (0.0, -0.000107599, 6.44468e-07, -8.77307e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16, d19):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (44.031, 2.3, 1.80518),  # 1
        (32.519, 7.41, 1.48749),
        (-73030.0, d3, None),
        (43.698, 2.2, 1.72916),
        (10.143, 5.84, None),  # 5
        (-94.83, 1.28, 1.48749),
        (11.5, 2.29, 1.84666),
        (17.005, d8, None),
        (INF, 0.8, None),
        (12.368, 5.12, 1.6935),  # 10
        (-34.92, 0.26, None),
        (12.095, 1.0, 1.76182),
        (6.605, 3.91, 1.497),
        (-33.193, d14, None),
        (-31.694, 1.21, 1.7725),  # 15
        (7.725, d16, None),
        (11.937, 5.24, 1.58313),
        (-12.844, 1.09, 1.84666),
        (-20.241, d19, None),
        (INF, 1.2, 1.51633),  # 20
        (INF, 1.6, 1.54771),
        (INF, 0.8, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7177092B2/example-2")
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
