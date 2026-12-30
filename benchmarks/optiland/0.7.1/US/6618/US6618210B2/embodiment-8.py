"""Zoom lens, 7 elements, 4.41 to 13.28 mm, f/2.5 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d4, d12, d14
    1: (INF, 13.9137, 1.11092, 2.567),
    2: (INF, 5.06449, 4.87076, 5.555),
    3: (INF, 1.40646, 9.20261, 10.223),
    4: (100.0, 13.9137, 0.81599, 2.86196),
    5: (100.0, 5.06449, 3.95939, 6.46634),
    6: (100.0, 1.40646, 7.45519, 11.97012),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00052742, -1.0626e-05, 1.6927e-07),
    12: (0.0, 0.002306, -8.1827e-06, 8.0844e-06),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-104.2415, 1.2, 1.6935),  # 1
        (5.3, 3.3438, None),
        (8.0044, 1.7471, 1.80809),
        (9.9324, d4, None),
        (INF, 0.2, None),  # 5
        (12.0603, 1.45, 1.6935),
        (-518.8844, 0.6334, None),
        (5.9602, 2.2477, 1.741),
        (35.0, 1.0, 1.84666),
        (6.0288, 0.9627, None),  # 10
        (8.4031, 0.8, 1.5254),
        (8.0498, d12, None),
        (58.0569, 2.0662, 1.51633),
        (-10.8016, d14, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.36, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-8")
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
