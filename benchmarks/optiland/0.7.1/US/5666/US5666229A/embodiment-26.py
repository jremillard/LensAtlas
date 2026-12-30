"""Zoom lens, 11 elements, 38.8217 to 110.5581 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10, d14, d20
    1: (2.0093, 3.5163, 2.7628, 13.8392, 9.2758),
    2: (11.3819, 1.9748, 4.3044, 5.4268, 31.8273),
    3: (17.2253, 1.0047, 5.2745, 1.6326, 49.9987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 1.532e-05, 5.645e-08, -2.664e-09, 2.089e-11),
}  # fmt: skip


def rows(d3, d8, d10, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (50.8321, 3.767, 1.5186),  # 1
        (-42.7845, 1.507, 1.86074),
        (-77.3101, d3, None),
        (-24.574, 1.256, 1.7481),
        (28.8867, 2.399, 1.80518),  # 5
        (-57.6325, 0.867, None),
        (-20.7985, 1.256, 1.81474),
        (-70.4325, d8, None),
        (121.903, 1.884, 1.62041),
        (-24.5523, d10, None),  # 10
        (INF, 1.884, None),
        (26.033, 3.265, 1.53996),
        (-13.392, 1.256, 1.80518),
        (-32.2562, d14, None),
        (-53.9376, 3.14, 1.80518),  # 15
        (-19.7511, 1.236, None),
        (-26.7343, 1.256, 1.84042),
        (-70.9049, 3.902, None),
        (-13.3254, 1.507, 1.77279),
        (-69.2724, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-26")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
