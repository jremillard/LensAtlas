"""Zoom lens, 16 elements, 28.978 to 290.521 mm, f/4.76 to 7.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31
    1: (0.901, 24.841, 21.195, 37.452573),
    2: (20.696, 10.507, 7.819, 76.02883),
    3: (36.668, 1.3, 0.9, 130.172309),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    30: (0.0, -1.2971e-05, -1.559e-09, -3.7768e-11, 1.5899e-13),
}  # fmt: skip


def rows(d5, d14, d21, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (101.108, 2.8, 1.84666),  # 1
        (59.095, 10.203, 1.48749),
        (-295.896, 0.1, None),
        (45.255, 6.0, 1.48749),
        (174.598, d5, None),  # 5
        (110.881, 1.6, 1.7725),
        (17.935, 5.1, None),
        (-102.031, 1.3, 1.7725),
        (36.19, 0.1, None),
        (28.555, 4.65, 1.80518),  # 10
        (-26.446, 1.0, 1.788),
        (-630.163, 1.732, None),
        (-31.197, 1.2, 1.804),
        (-270.431, d14, None),
        (INF, 0.65, None),  # 15
        (53.477, 4.0, 1.497),
        (-45.246, 0.12, None),
        (40.401, 3.3, 1.48749),
        (-392.693, 2.538, None),
        (-43.283, 1.25, 1.84666),  # 20
        (-184.143, d21, None),
        (42.736, 4.7, 1.497),
        (-148.858, 4.519, None),
        (260.713, 1.65, 1.7725),
        (63.915, 1.2, None),  # 25
        (73.603, 3.7, 1.51823),
        (-250.429, 0.15, None),
        (37.201, 4.4, 1.54814),
        (-189.167, 4.247, None),
        (-169.429, 1.5, 1.83481),  # 30
        (48.408, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6324018B1/embodiment-10")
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
