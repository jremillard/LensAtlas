"""Zoom lens, 14 elements, 5.97 to 56.4 mm, f/0.9 to 1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (0.9, 34.37, 3.09, 0.0),
    2: (22.12, 8.96, 7.28, 0.0),
    3: (33.67, 2.91, 1.78, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, -2.5802e-05, -2.2055e-08, -4.0327e-10, -1.885e-12),
}  # fmt: skip


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (119.686, 2.0, 1.80518),  # 1
        (47.086, 11.0, 1.60311),
        (-261.938, 0.1, None),
        (44.168, 5.83, 1.7725),
        (151.587, d5, None),  # 5
        (61.389, 1.5, 1.804),
        (14.495, 5.08, None),
        (-20.09, 1.5, 1.7725),
        (17.012, 3.7, 1.84666),
        (-521.517, d10, None),  # 10
        (-24.077, 1.5, 1.72916),
        (-143.563, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),
        (INF, 2.8, None),  # 15
        (162.914, 5.8, 1.6968),
        (-25.889, 0.1, None),
        (33.448, 4.3, 1.48749),
        (13093.563, 3.36, None),
        (-23.722, 1.7, 1.84666),  # 20
        (-56.63, 7.59, None),
        (27.856, 5.76, 1.58913),
        (-125.505, 0.1, None),
        (17.183, 4.6, 1.48749),
        (30.732, 4.08, None),  # 25
        (18.621, 1.4, 1.84666),
        (10.088, 1.46, None),
        (17.558, 5.7, 1.6968),
        (-73.408, 5.73, None),
        (INF, 5.7, 1.49782),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815323A/embodiment-2")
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
