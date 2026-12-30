"""Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.9 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (4.933, 14.358, 7.249501),
    2: (11.853, 7.437, 24.382577),
    3: (16.913, 2.377, 51.015753),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.3413e-05, 1.4744e-07, 4.3055e-09),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (24.137, 1.2, 1.80518),  # 1
        (18.493, 0.3, None),
        (16.628, 3.13, 1.48749),
        (76.831, d4, None),
        (INF, 2.1, None),  # 5
        (-12.54, 1.2, 1.7725),
        (60.207, 3.42, 1.76182),
        (-14.176, 0.15, None),
        (82.068, 2.2, 1.51823),
        (-17.833, 0.8, None),  # 10
        (-11.951, 1.2, 1.80518),
        (91.76, 3.75, 1.6968),
        (-12.508, d13, None),
        (-31.577, 2.74, 1.84666),
        (-19.29, 0.98, None),  # 15
        (-21.191, 1.54, 1.7725),
        (-211.645, 3.15, None),
        (-24.322, 1.85, 1.6968),
        (-112.441, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166828A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
