"""Zoom projection lens, 11 elements, 20.54 to 32.05 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d10, d14, d16, d20, d24
    1: (INF, 0.83134, 14.00949, 14.45606, 12.9096, 2.08219, 0.70536, 9.1042),
    2: (INF, 0.83134, 5.70622, 9.48876, 18.33358, 1.85866, 8.77547, 9.1042),
    3: (INF, 0.83134, 1.22241, 0.7, 23.89794, 0.7, 17.64233, 9.1042),
    4: (7200.0, 0.8734, 14.00949, 14.45606, 12.9096, 2.08219, 0.70536, 9.1042),
    5: (1700.0, 1.00731, 14.00949, 14.45606, 12.9096, 2.08219, 0.70536, 9.1042),
    6: (1000.0, 1.12726, 14.00949, 14.45606, 12.9096, 2.08219, 0.70536, 9.1042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.03893e-05, -6.28981e-08, 2.15774e-10, -2.68827e-13, 7.52135e-17),
    4: (0.0, 9.2681e-06, -7.92267e-08, 1.70009e-10, 3.77076e-14, -9.28005e-16),
    19: (0.0, -1.74477e-05, -2.15534e-08, -2.18198e-11, 1.3202e-13, 9.24183e-16),
    20: (0.0, -7.76948e-06, -1.76136e-08, 3.25435e-11, -7.54099e-14, 1.10428e-15),
}  # fmt: skip


def rows(d6, d8, d10, d14, d16, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (40.00375, 2.0, 1.746398),  # 1
        (20.08345, 7.11, None),
        (84.78046, 2.5, 1.531987),
        (26.83627, 12.17, None),
        (-23.27356, 1.65, 1.488976),  # 5
        (-101.45165, d6, None),
        (-168.29559, 4.5, 1.753999),
        (-37.25336, d8, None),
        (42.9031, 3.85, 1.753999),
        (252.62854, d10, None),  # 10
        (64.85383, 3.8, 1.775817),
        (-64.85383, 1.3, 1.854159),
        (-2109.01157, 8.8, None),
        (INF, d14, None),
        (-20.24525, 1.15, 1.746398),  # 15
        (88.78303, d16, None),
        (56.01143, 8.6, 1.488976),
        (-23.65127, 0.5, None),
        (-182.59351, 3.55, 1.531987),
        (-50.51247, d20, None),  # 20
        (48.32359, 6.35, 1.488976),
        (-78.90134, 1.73, None),
        (INF, 29.2, 1.518052),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7190528B2/embodiment-1")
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
