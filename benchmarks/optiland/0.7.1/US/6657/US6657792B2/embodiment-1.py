"""Zoom lens, 8 elements, 39.28 to 200 mm, f/5.8 to 14.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d10, d14
    1: (2.5, 4.0, 13.88, 9.362782),
    2: (11.63, 4.0, 4.75, 39.76376),
    3: (11.72, 0.5, 8.16, 31.37986),
    4: (17.59, 0.5, 2.3, 86.5428),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 6.5922e-05, -2.0286e-07, 0.0),
    11: (0.0, 2.027e-05, -1.9872e-07, 9.7064e-09),
    12: (0.0, -7.9376e-05, 1.2147e-07, 0.0),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-24.99, 1.5, 1.84666),  # 1
        (-40.187, 0.1, None),
        (29.998, 3.0, 1.48749),
        (-55.568, d4, None),
        (-31.413, 1.0, 1.883),  # 5
        (11.786, 2.78, 1.84666),
        (74.437, d7, None),
        (13.198, 1.2, 1.84666),
        (8.777, 5.59, 1.58636),
        (-25.902, d10, None),  # 10
        (33.087, 2.9, 1.58547),
        (286.686, 5.29, None),
        (-9.899, 1.5, 1.72916),
        (-1005.374, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6657792B2/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
