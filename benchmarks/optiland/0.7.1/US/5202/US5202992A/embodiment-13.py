"""Zoom lens, 13 elements, 6.7 to 51.17 mm, f/1.84 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d23
    1: (0.7, 19.4, 6.73, 5.87, 2.0),
    2: (9.88, 10.22, 3.75, 8.85, 2.00159),
    3: (17.7, 2.4, 9.85, 2.75, 1.999646),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-3.3358, 6.5702e-05, 0.0),
    21: (-4.4664, -1.0191e-05, -1.0643e-08),
}  # fmt: skip


def rows(d5, d10, d14, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (53.794, 0.8, 1.80518),  # 1
        (23.147, 4.1, 1.51633),
        (-52.204, 0.2, None),
        (17.888, 2.55, 1.62299),
        (39.611, d5, None),  # 5
        (32.209, 0.65, 1.7725),
        (8.204, 2.8, None),
        (-9.802, 0.6, 1.713),
        (9.802, 1.8, 1.84666),
        (-384.439, d10, None),  # 10
        (12.997, 1.6, 1.492),
        (12.441, 0.6, None),
        (16.5, 1.9, 1.6968),
        (52.179, d14, None),
        (-189.706, 1.9, 1.7725),  # 15
        (-18.112, 0.2, None),
        (18.618, 3.1, 1.6968),
        (-13.548, 0.8, 1.80518),
        (45.987, d19, None),
        (-20.0, 1.8, 1.492),  # 20
        (-14.395, 3.5, None),
        (INF, 4.9, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5202992A/embodiment-13")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
