"""Zoom lens, 14 elements, 16.3 to 43.7 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d15, d18, d24
    1: (55.54, 2.35, 15.4, 37.2),
    2: (32.6, 5.33, 12.42, 41.84),
    3: (15.6, 10.05, 7.69, 47.79),
    4: (5.0, 15.45, 2.3, 55.44),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -1.734e-05, -2.7573e-09, -5.6998e-11),
    19: (-1.0, -1.0443e-05, 1.6453e-09, 0.0),
}  # fmt: skip


def rows(d8, d15, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (61.603, 1.6, 1.6968),  # 1
        (18.301, 9.2, None),
        (115.695, 1.5, 1.713),
        (31.88, 3.86, None),
        (55.465, 2.2, 1.52538),  # 5
        (43.39, 5.56, None),
        (561.84, 2.65, 1.84666),
        (-118.851, d8, None),
        (125.769, 2.07, 1.48749),
        (-335.866, 0.2, None),  # 10
        (60.094, 3.65, 1.497),
        (-60.094, 0.4, None),
        (38.011, 5.93, 1.48749),
        (-29.48, 1.3, 1.6727),
        (-144.045, d15, None),  # 15
        (-60.055, 3.05, 1.80518),
        (-16.694, 1.2, 1.762),
        (74.773, d18, None),
        (-1915.812, 0.1, 1.52972),
        (-1915.812, 4.76, 1.58913),  # 20
        (-31.027, 0.1, None),
        (236.582, 1.3, 1.8061),
        (19.571, 5.88, 1.48749),
        (-56.464, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106520B2/embodiment-7")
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
