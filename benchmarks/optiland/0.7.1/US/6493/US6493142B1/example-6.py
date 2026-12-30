"""Zoom lens, 8 elements, 30.9 to 87.5 mm, f/4.6 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d16
    1: (10.73, 6.456515),
    2: (3.39, 33.523997),
    3: (1.3, 55.383223),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 9.0415e-05, 2.71523e-07, 1.43514e-08, -9.05109e-11),
}  # fmt: skip


def rows(d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (14.19, 1.82, 1.622992),  # 1
        (42.058, 0.72, None),
        (-19.094, 1.5, 1.806098),
        (17.846, 0.4, None),
        (55.703, 2.63, 1.72342),  # 5
        (-19.459, 0.2, None),
        (62.723, 2.15, 1.48749),
        (-17.568, 0.9, 1.882997),
        (-33.482, 1.1, None),
        (INF, 1.0, None),  # 10
        (-1134.012, 2.2, 1.48749),
        (-14.203, d12, None),
        (-83.449, 2.75, 1.58306),
        (-40.201, 4.54, None),
        (-9.213, 1.2, 1.712995),  # 15
        (-42.546, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6493142B1/example-6")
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
