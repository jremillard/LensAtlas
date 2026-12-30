"""Zoom lens, 16 elements, 1 to 21.061 mm, f/1.65 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d23, d28, d30
    1: (0.188, 9.932, 1.779, 0.535, 0.581684),
    2: (7.97, 2.15, 0.733, 1.581, 0.581237),
    3: (9.308, 0.812, 2.054, 0.26, 0.582216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-0.535226, -0.00367375, -0.000340086, 1.00074e-05, -2.34761e-05),
    24: (-0.317306, -0.000539214, -3.00931e-05, 5.32791e-06, 1.18175e-07),
}  # fmt: skip


def rows(d7, d14, d23, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (24.3809, 0.502, 1.84666),  # 1
        (13.954, 1.532, 1.456),
        (-214.7871, 0.05, None),
        (13.1105, 0.831, 1.603),
        (46.9098, 0.05, None),  # 5
        (9.406, 0.871, 1.497),
        (23.8113, d7, None),
        (15.8186, 0.176, 1.83481),
        (1.9593, 1.095, None),
        (-8.0108, 0.151, 1.883),  # 10
        (25.7611, 0.05, None),
        (3.4385, 0.814, 1.80809),
        (-8.9759, 0.151, 1.883),
        (6.3992, d14, None),
        (INF, 0.628, None),  # 15
        (-5.9219, 0.151, 1.7495),
        (4.7066, 0.548, 1.84666),
        (-19.4034, 0.151, None),
        (15.6193, 1.228, 1.58913),
        (-2.1337, 0.213, 1.883),  # 20
        (-7.7932, 0.085, None),
        (-21.9672, 1.221, 1.497),
        (-3.0471, d23, None),
        (5.2667, 1.253, 1.58913),
        (179.9768, 0.126, None),  # 25
        (5.4066, 0.151, 1.84666),
        (3.0843, 1.03, 1.48749),
        (12.1193, d28, None),
        (INF, 3.905, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7245442B2/embodiment-3")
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
