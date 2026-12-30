"""Zoom lens, 10 elements, 4.380 to 41.172 mm, f/3.240 to 5.897. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19
    1: (0.575, 13.831, 4.313, 3.104),
    2: (8.572, 5.768, 10.455, 3.0),
    3: (18.756, 1.1, 14.633, 2.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-38.08605, -0.001933574, 0.0001102705, -2.367617e-06, 1.321229e-08),
    9: (-6.11824, -0.000893066, 0.000100616, -2.016335e-06, 0.0),
    13: (-0.92295, 0.0002541269, -1.302114e-05, 1.165031e-05, -1.736424e-07),
    14: (-9.34473, 0.0005361785, -1.219555e-05, 1.15517e-05, 0.0),
    18: (0.49483, 0.0002748435, 0.0, 0.0, 0.0),
    19: (-0.99753, 0.0005341231, -1.101354e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (23.404, 0.93, 1.931644),  # 1
        (17.14, 2.71, 1.497436),
        (56.074, 0.1, None),
        (26.611, 1.88, 1.822682),
        (91.0, d5, None),  # 5
        (86.195, 0.6, 1.872825),
        (5.994, 2.66, None),
        (-80.217, 0.66, 1.798889),
        (8.536, 0.28, None),
        (9.735, 1.19, 1.92286),  # 10
        (99.0, d11, None),
        (INF, 0.3, None),
        (4.643, 1.53, 1.579828),
        (-14.681, 0.1, None),
        (5.628, 1.14, 1.651599),  # 15
        (8.856, 0.45, 1.856256),
        (3.206, d17, None),
        (35.037, 1.67, 1.496997),
        (-12.728, d19, None),
        (INF, 0.3, 1.516798),  # 20
        (INF, 0.3, None),
        (INF, 0.5, 1.516798),
        (INF, 0.4, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369023B2/embodiment-1")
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
