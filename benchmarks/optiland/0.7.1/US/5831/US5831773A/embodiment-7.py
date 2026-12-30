"""Zoom lens, 11 elements, 0.92129 to 1.73881 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.046  # no value depends on it

POSITIONS = {  # object distance, d7, d20
    1: (INF, 1.72395, 2.18755),
    2: (INF, 0.44207, 2.86615),
    3: (INF, 0.07346, 3.20545),
    4: (37.9975, 1.79444, 2.187776),
    5: (57.699, 0.48929, 2.866314),
    6: (67.5498, 0.114, 3.205567),
    7: (6.4874, 2.05604, 2.193349),
    8: (6.4874, 0.77416, 2.879061),
    9: (6.4874, 0.40555, 3.222985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.849, 0.0449, 0.012657, 0.0062568, 0.0041917),
}  # fmt: skip


def rows(d7, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (3.8201, 0.1269, 1.804109),  # 1
        (0.9125, 1.0448, None),
        (-10.1311, 0.1194, 1.804109),
        (1.3851, 0.3358, 1.5168),
        (2.8698, 0.0666, None),  # 5
        (2.203, 0.3731, 1.79504),
        (-11.2006, d7, None),
        (1.6431, 0.209, 1.58913),
        (-20.2373, 0.0075, None),
        (2.7168, 0.1642, 1.58913),  # 10
        (6.9593, 0.1119, None),
        (INF, 0.1119, None),
        (6.2858, 0.597, 1.5168),
        (-0.8644, 0.2537, 1.79631),
        (3.2636, 0.0522, None),  # 15
        (10.1484, 0.1306, 1.80384),
        (1.3198, 0.3731, 1.48749),
        (-1.4804, 0.0075, None),
        (-20.9301, 0.2015, 1.58913),
        (-2.108, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831773A/embodiment-7")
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
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_9"] = focus(lens)
print(json.dumps(out))
