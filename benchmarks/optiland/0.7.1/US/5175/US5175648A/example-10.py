"""Zoom lens, 10 elements, 29.07 to 78.17 mm, f/3.22 to 7.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (9.6, 10.5, 8.506822),
    2: (5.06, 6.24, 23.66825),
    3: (1.6, 3.6, 46.49678),
}

ASPHERES = {  # surface: K, A4, A6
    13: (0.048083, 4.73156e-05, 9.53306e-08),
    15: (9.14536, 8.20679e-06, 1.2382e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-41.306, 0.8, 1.7725),  # 1
        (214.733, 0.5, None),
        (26.064, 1.0, 1.7859),
        (13.868, 2.5, None),
        (18.342, 3.6, 1.68893),  # 5
        (52.587, d6, None),
        (27.813, 2.5, 1.51633),
        (192.426, 0.2, None),
        (17.114, 2.21, 1.80518),
        (9.217, 4.0, 1.51823),  # 10
        (-38.755, 0.8, None),
        (-16.492, 2.0, 1.492),
        (-13.484, d13, None),
        (-31.825, 2.5, 1.492),
        (-35.627, 0.2, None),  # 15
        (-26.118, 2.5, 1.72825),
        (-15.199, 4.29, None),
        (-10.943, 1.2, 1.7725),
        (-258.791, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-10")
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
