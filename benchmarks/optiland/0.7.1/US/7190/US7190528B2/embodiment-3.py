"""Zoom projection lens, 11 elements, 20.55 to 32.05 mm, f/1.75. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d8, d10, d14, d20, d24
    1: (INF, 0.80742, 18.54472, 11.0283, 12.62326, 0.7, 9.11249),
    2: (INF, 0.80742, 7.91422, 7.76763, 16.8083, 10.40612, 9.11249),
    3: (INF, 0.80742, 1.08868, 0.7, 21.91464, 19.19295, 9.11249),
    4: (7200.0, 0.85347, 18.54472, 11.0283, 12.62326, 0.7, 9.11249),
    5: (1700.0, 0.99998, 18.54472, 11.0283, 12.62326, 0.7, 9.11249),
    6: (1000.0, 1.13112, 18.54472, 11.0283, 12.62326, 0.7, 9.11249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.39002e-05, -7.85335e-08, 2.8284e-10, -5.10385e-13, 4.8267e-16),
    4: (0.82, 9.67314e-06, -9.28713e-08, 1.78722e-10, -1.30937e-13, -4.7643e-16),
    19: (0.0, -1.84241e-05, -2.5206e-08, 1.57386e-11, -5.29428e-14, 8.63637e-16),
    20: (4.58709, -2.79208e-06, -1.71898e-08, 1.27531e-10, -3.76035e-13, 1.37862e-15),
}  # fmt: skip


def rows(d6, d8, d10, d14, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (40.0, 2.0, 1.746398),  # 1
        (20.84646, 6.48, None),
        (79.11466, 2.5, 1.531987),
        (27.49184, 11.88, None),
        (-24.51906, 1.65, 1.488976),  # 5
        (-159.56948, d6, None),
        (-217.26019, 4.27, 1.753999),
        (-39.16574, d8, None),
        (41.46397, 3.46, 1.753999),
        (173.59183, d10, None),  # 10
        (68.77912, 3.78, 1.775817),
        (-68.77912, 1.3, 1.854159),
        (-370.86456, 8.29, None),
        (INF, d14, None),
        (-20.61697, 1.15, 1.746398),  # 15
        (75.84888, 2.61, None),
        (51.47248, 8.84, 1.498306),
        (-24.57231, 0.99, None),
        (-154.65491, 3.94, 1.531987),
        (-48.21169, d20, None),  # 20
        (49.63966, 5.97, 1.488976),
        (-97.49254, 1.73, None),
        (INF, 29.2, 1.518052),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7190528B2/embodiment-3")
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
