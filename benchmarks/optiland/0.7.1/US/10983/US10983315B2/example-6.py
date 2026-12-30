"""Zoom lens, 14 elements, 16.48 to 33.75 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 13
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d21, d23, d26
    1: (27.41, 1.42, 11.02, 11.482574),
    2: (11.26, 3.2, 9.24, 19.147182),
    3: (1.77, 4.34, 8.1, 29.612196),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.1865e-05, -2.3678e-08, 1.1358e-11, 1.1654e-14, -1.9116e-18),
    2: (-1.0908, 2.6285e-05, 8.5778e-08, -3.5421e-10, 7.8718e-13, -5.5703e-15),
    3: (0.0, -0.0001221, 5.2126e-07, -1.453e-09, 1.7965e-12, 0.0),
    4: (0.91838, -0.00011915, 6.0146e-07, -1.9362e-09, 3.6929e-12, 0.0),
    21: (0.0, 4.0811e-05, 2.934e-07, 8.9338e-10, 3.0453e-11, 0.0),
    23: (0.0, 6.1229e-06, -7.6025e-08, -7.2438e-10, 1.9471e-12, 0.0),
}  # fmt: skip


def rows(d8, d21, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (104.054, 2.5, 1.76802),  # 1
        (13.602, 12.0, None),
        (64.613, 1.8, 1.8322),
        (35.368, 2.86, None),
        (-127.884, 1.0, 1.59522),  # 5
        (57.293, 0.2, None),
        (37.99, 5.72, 1.8061),
        (-124.87, d8, None),
        (-78.343, 2.41, 1.78442),
        (-45.72, 1.71, None),  # 10
        (21.878, 4.06, 1.77888),
        (197.854, 2.82, None),
        (INF, 2.67, None),
        (-48.298, 0.74, 1.91138),
        (26.393, 0.15, None),  # 15
        (14.877, 5.52, 1.497),
        (-42.678, 0.15, None),
        (21.573, 1.0, 1.8515),
        (11.767, 8.22, 1.5656),
        (-10.812, 1.0, 1.8322),  # 20
        (-48.387, d21, None),
        (322.013, 1.12, 1.83707),
        (28.916, d23, None),
        (47.935, 7.55, 1.5927),
        (-70.015, 1.1, 1.83481),  # 25
        (-321.558, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10983315B2/example-6")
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
