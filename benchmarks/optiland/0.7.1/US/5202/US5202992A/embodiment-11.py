"""Zoom lens, 13 elements, 7.2 to 41.68 mm, f/1.84 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d14, d19, d23
    1: (0.7, 17.2, 4.84, 4.41, 2.12),
    2: (8.97, 8.93, 3.39, 5.86, 1.894192),
    3: (15.47, 2.43, 7.34, 1.91, 2.059953),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (11.381, 0.00023706, 1.0552e-06, 0.0),
    21: (5.7621, 0.0001531, -2.372e-06, -4.8691e-09),
}  # fmt: skip


def rows(d5, d10, d14, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (81.285, 0.8, 1.80518),  # 1
        (23.074, 3.9, 1.58913),
        (-65.224, 0.2, None),
        (18.874, 2.6, 1.62299),
        (83.931, d5, None),  # 5
        (113.224, 0.65, 1.713),
        (7.922, 2.5, None),
        (-10.842, 0.6, 1.6968),
        (11.737, 1.7, 1.84666),
        (-61.554, d10, None),  # 10
        (9.543, 2.2, 1.6968),
        (18.99, 0.5, None),
        (105.609, 1.6, 1.492),
        (26.429, d14, None),
        (26.998, 1.8, 1.7725),  # 15
        (-32.348, 0.2, None),
        (20.766, 0.8, 1.84666),
        (7.019, 3.4, 1.713),
        (7196.298, d19, None),
        (-17.539, 1.8, 1.492),  # 20
        (-27.265, 1.69, None),
        (INF, 4.9, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5202992A/embodiment-11")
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
