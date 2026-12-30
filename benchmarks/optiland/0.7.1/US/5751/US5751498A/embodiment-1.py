"""Zoom lens, 8 elements, 39.1 to 102 mm, f/3.9 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14
    1: (11.49, 8.994862),
    2: (5.32, 34.593542),
    3: (2.87, 61.117995),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 6.9412e-05, 2.9909e-07, 4.2828e-09),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (17.992, 2.1, 1.51633),  # 1
        (30.803, 1.88, None),
        (-13.957, 1.74, 1.804),
        (-33.036, 1.75, None),
        (153.568, 3.24, 1.51742),  # 5
        (-14.922, 0.1, None),
        (55.595, 3.55, 1.51821),
        (-10.787, 1.6, 1.834),
        (-22.425, d9, None),
        (-40.015, 2.67, 1.58547),  # 10
        (-22.871, 4.29, None),
        (-10.015, 1.5, 1.7725),
        (-125.591, 2.0, 1.80518),
        (-52.499, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5751498A/embodiment-1")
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
