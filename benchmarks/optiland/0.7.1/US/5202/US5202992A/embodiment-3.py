"""Zoom lens, 12 elements, 8.8 to 49.98 mm, f/2 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d21
    1: (1.035, 17.5, 7.014, 9.2, 1.8),
    2: (11.36, 7.175, 6.209, 10.005, 1.795127),
    3: (15.81, 2.725, 12.229, 3.985, 1.798371),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.30254, -5.2583e-05, 7.6184e-08, -5.39289e-09, 1.23222e-10),
    18: (3.82172, -4.80343e-05, 1.81638e-07, -7.15364e-09, 4.83428e-11),
}  # fmt: skip


def rows(d5, d10, d12, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (61.672, 0.9, 1.80518),  # 1
        (23.949, 4.3, 1.51633),
        (-67.117, 0.2, None),
        (17.947, 3.1, 1.62299),
        (60.033, d5, None),  # 5
        (29.558, 0.7, 1.72),
        (7.85, 2.8, None),
        (-10.41, 0.7, 1.6968),
        (12.386, 1.8, 1.84666),
        (-98.185, d10, None),  # 10
        (21.07, 1.8, 1.6968),
        (219.381, d12, None),
        (90.216, 1.7, 1.62299),
        (-33.26, 0.2, None),
        (36.082, 0.95, 1.84666),  # 15
        (11.158, 3.8, 1.6968),
        (-35.044, d17, None),
        (-50.0, 0.8, 1.583),
        (-46.872, 2.0, None),
        (INF, 4.73, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5202992A/embodiment-3")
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
