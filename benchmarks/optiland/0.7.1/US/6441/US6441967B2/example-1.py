"""Zoom lens, 12 elements, 17.259 to 34 mm, f/3.6 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d12, d21
    1: (INF, 28.43082, 5.19765, 38.4796),
    2: (INF, 12.78091, 5.19765, 46.68786),
    3: (INF, 0.99036, 5.19765, 58.05315),
    4: (194.2919, 32.39782, 1.23064, 38.4796),
    5: (201.7339, 16.60395, 1.37461, 46.68786),
    6: (202.1591, 4.97107, 1.21693, 58.05315),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.5041, 7.1298e-06, -2.1091e-09, 3.335e-11, -2.4539e-14),
}  # fmt: skip


def rows(d9, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (50.8647, 2.5, 1.794997),  # 1
        (19.4698, 7.0, None),
        (44.6225, 0.1, 1.50625),
        (28.5637, 2.0, 1.794997),
        (22.175, 8.2, None),  # 5
        (-121.0976, 1.7, 1.744),
        (49.6768, 6.8, None),
        (58.0531, 4.5, 1.79504),
        (-148.4701, d9, None),
        (51.4552, 1.0, 1.788),  # 10
        (22.8785, 3.8, 1.50137),
        (-55.6169, d12, None),
        (INF, 1.5, None),
        (17.6455, 14.2, 1.53996),
        (-26.1699, 1.3, 1.794997),  # 15
        (30.7167, 0.7, None),
        (78.5727, 1.3, 1.834),
        (14.0744, 5.3, 1.49782),
        (-23.1281, 0.1, None),
        (162.2331, 1.6, 1.53996),  # 20
        (-162.2331, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6441967B2/example-1")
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
