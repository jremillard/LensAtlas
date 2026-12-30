"""Zoom lens, 12 elements, 7.2 to 40.99 mm, f/1.64 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d21
    1: (1.0, 16.4, 5.24, 4.67, 2.0),
    2: (11.2, 6.2, 4.45, 5.46, 1.99708),
    3: (15.4, 2.0, 8.42, 1.49, 1.996391),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.94404, -4.57908e-05, 8.90194e-08, -5.39124e-09, 1.23222e-10),
    18: (-31.1174, -7.81744e-05, 4.95831e-07, -2.91924e-08, 2.94816e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (36.672, 0.8, 1.80518),  # 1
        (18.789, 3.8, 1.51633),
        (-52.851, 0.2, None),
        (14.502, 2.0, 1.62299),
        (23.419, d5, None),  # 5
        (18.367, 0.65, 1.7725),
        (7.407, 2.5, None),
        (-10.46, 0.6, 1.6968),
        (10.46, 1.7, 1.84666),
        (174.263, d10, None),  # 10
        (13.897, 1.8, 1.6968),
        (38.897, d12, None),
        (250.208, 1.8, 1.62299),
        (-19.212, 0.53, None),
        (19.084, 0.77, 1.84666),  # 15
        (7.895, 3.1, 1.6968),
        (-73.283, d17, None),
        (50.0, 1.8, 1.492),
        (41.439, 1.64, None),
        (INF, 4.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5202992A/embodiment-5")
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
