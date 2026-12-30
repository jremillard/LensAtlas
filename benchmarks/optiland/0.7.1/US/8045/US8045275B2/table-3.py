"""Zoom lens, 11 elements, 12 to 23.19 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.57  # no value depends on it

POSITIONS = {  # object distance, d9, d11, d20
    1: (INF, 20.58763, 3.95531, 22.24374),
    2: (INF, 9.85571, 3.95531, 28.58584),
    3: (INF, 1.74991, 3.95531, 37.8417),
    4: (165.30458, 22.39294, 2.15, 22.24374),
    5: (168.3542, 11.66102, 2.15, 28.58584),
    6: (180.0, 3.55522, 2.15, 37.8417),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 1.17858e-05, -4.46786e-09, -1.01693e-10, -3.49263e-14),
    19: (1.0, -5.89604e-05, -1.29665e-07, -2.95353e-09, 0.0),
}  # fmt: skip


def rows(d9, d11, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (31.1, 2.5, 1.8047),  # 1
        (15.025, 6.6, None),
        (40.84, 1.5, 1.90366),
        (13.0, 5.17, None),
        (-141.4, 4.9, 1.56732),  # 5
        (-15.38, 1.2, 1.7725),
        (90.0, 0.81, None),
        (37.716, 4.28, 1.72825),
        (-48.47, d9, None),
        (52.71, 2.17, 1.7433),  # 10
        (-247.8, d11, None),
        (INF, 1.92, None),
        (14.27, 5.0, 1.51823),
        (-27.05, 0.92, 1.7725),
        (71.38, 3.52, None),  # 15
        (22.3, 1.0, 1.90366),
        (10.57, 6.2, 1.497),
        (-15.814, 0.67, None),
        (-23.28, 1.57, 1.8047),
        (-125.2, d20, None),  # 20
        (INF, 2.79, 1.5168),
        (INF, 1.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8045275B2/table-3")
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
