"""Zoom lens, 12 elements, 25.3 to 99.8 mm, f/4.66 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18, d24
    1: (1.0, 18.9434, 4.3238, 31.988),
    2: (14.694, 8.4253, 2.0731, 46.041),
    3: (31.3743, 1.3056, 1.0, 60.285),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.4917e-05, 2.7749e-08, 8.7978e-10, -3.9144e-12),
    21: (0.0, -6.9985e-05, -3.2036e-07, 1.4339e-09, -2.2565e-11),
}  # fmt: skip


def rows(d5, d11, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 2.4, 1.84666),  # 1
        (115.3975, 4.856, 1.6968),
        (-172.0825, 0.2, None),
        (49.7631, 3.81, 1.6968),
        (111.1101, d5, None),  # 5
        (78.9502, 1.2, 1.7725),
        (16.1844, 6.586, None),
        (-22.881, 1.2, 1.7725),
        (51.3956, 0.2, None),
        (39.9198, 2.484, 1.84666),  # 10
        (-66.3029, d11, None),
        (INF, 1.0, None),
        (23.2661, 2.775, 1.60311),
        (-240.7362, 0.2, None),
        (21.8362, 2.674, 1.497),  # 15
        (868.045, 2.241, None),
        (-20.5162, 1.2, 1.80518),
        (-127.4413, d18, None),
        (45.4069, 3.074, 1.67003),
        (-28.783, 3.494, None),  # 20
        (110.1787, 1.2, 1.7859),
        (20.1863, 0.282, None),
        (16.0292, 1.992, 1.48749),
        (22.0705, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5768029A/example-2")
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
