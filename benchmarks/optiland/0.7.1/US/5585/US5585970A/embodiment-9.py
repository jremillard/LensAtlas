"""Zoom lens, 13 elements, 24.7 to 116.995 mm, f/3.53 to 5.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23
    1: (47.8052, 1.0, 20.9948, 38.09689),
    2: (16.5638, 9.0924, 11.0192, 56.57708),
    3: (1.0, 27.4128, 1.0, 95.473171),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.073e-05, -6.607e-09, 8.487e-12, -1.739e-14),
    20: (0.0, -9.966e-06, -2.058e-08, 1.242e-10, -2.184e-13),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-102.5666, 2.0, 1.744),  # 1
        (27.7615, 2.7, None),
        (47.1181, 9.2, 1.80518),
        (-127.4792, 2.0, 1.62041),
        (41.116, d5, None),  # 5
        (43.01, 1.3, 1.80518),
        (27.5706, 6.0, 1.48749),
        (-125.6222, 0.1, None),
        (48.604, 7.0, 1.48749),
        (-34.6797, 1.3, 1.8306),  # 10
        (-104.3509, 0.1, None),
        (41.6905, 5.0, 1.62041),
        (-378.6553, d13, None),
        (INF, 1.5, None),
        (-310.6938, 3.5, 1.7552),  # 15
        (-25.7149, 1.1, 1.51454),
        (43.2109, 1.8, None),
        (-44.413, 1.1, 1.744),
        (222.768, d19, None),
        (76.1804, 7.0, 1.48749),  # 20
        (-22.9066, 1.0, None),
        (-20.1997, 1.5, 1.80518),
        (-28.6184, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585970A/embodiment-9")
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
