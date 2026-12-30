"""Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.8 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d5, d13, d15
    1: (INF, 15.85385, 4.32351, 1.5),
    2: (INF, 6.54122, 1.85062, 6.89493),
    3: (INF, 1.4, 3.96678, 15.29796),
    4: (100.0, 15.85385, 4.03823, 1.78528),
    5: (100.0, 6.54122, 1.3, 7.44555),
    6: (100.0, 1.4, 2.0, 17.26474),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0010487, -5.3327e-05, 7.6639e-06),
    13: (0.0, 0.0013444, 8.8157e-06, 1.2513e-06),
}  # fmt: skip


def rows(d5, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (39.0476, 2.6, 1.80518),  # 1
        (-19.431, 1.0, 1.51823),
        (3.395, 3.7624, None),
        (-33.9405, 1.8749, 1.8061),
        (-88.4233, d5, None),  # 5
        (INF, 1.0, None),
        (9.7867, 1.9, 1.58913),
        (-24.5487, 0.1, None),
        (6.6104, 3.1, 1.51633),
        (-13.6455, 1.0, 1.801),  # 10
        (8.6857, 0.9, None),
        (-87.4306, 1.6, 1.58913),
        (55.1334, d13, None),
        (12.8217, 2.0, 1.48749),
        (-19.0137, d15, None),  # 15
        (INF, 1.9, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.15, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
