"""Zoom lens, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d11, d15, d20, d28
    1: (0.8, 4.74, 1.42, 4.72, 2.13),
    2: (6.54, 2.44, 3.64, 2.5, 2.13),
    3: (18.17, 0.54, 5.47, 0.68, 2.13),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.8344e-05, 1.99462e-08, 9.0222e-10),
    20: (0.0, 0.000194349, 3.07401e-06, -2.67122e-08),
}  # fmt: skip


def rows(d6, d11, d15, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (22.492, 0.8, 1.7432),  # 1
        (11.236, 3.4, None),
        (469.614, 0.8, 1.7432),
        (12.57, 1.25, None),
        (14.433, 1.89, 1.80518),  # 5
        (28.16, d6, None),
        (22.279, 0.8, 1.84666),
        (10.752, 1.9, 1.7725),
        (-35.126, 0.1, None),
        (11.879, 1.2, 1.7725),  # 10
        (37.124, d11, None),
        (INF, 1.0, None),
        (-16.164, 1.2, 1.84666),
        (-7.722, 0.7, 1.56757),
        (10.696, d15, None),  # 15
        (-10.106, 0.7, 1.84666),
        (16.408, 1.6, 1.7725),
        (-17.585, 0.1, None),
        (30.283, 1.8, 1.7432),
        (-13.325, d20, None),  # 20
        (-24.418, 0.8, 1.80518),
        (-52.777, 1.4, None),
        (-9.666, 1.5, 1.6968),
        (-8.474, 0.1, None),
        (11.918, 2.2, 1.6968),  # 25
        (40.575, 2.2, None),
        (INF, 5.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739960A/embodiment-2")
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
