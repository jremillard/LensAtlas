"""Zoom lens, 10 elements, 4.841 to 45.005 mm, f/1.46 to 2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.7, 14.01, 6.063, 1.015, 1.489464),
    2: (10.44, 4.27, 1.423, 5.655, 1.487687),
    3: (13.218, 1.492, 4.824, 2.254, 1.47847),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (1.19086, 0.00067636, 3.84156e-05, -3.5863e-07),
    11: (-0.652397, -9.97655e-05, -3.13284e-07, 0.0),
    12: (-7.30379, -2.08333e-05, -3.28248e-08, 0.0),
    16: (0.306179, -0.000243589, -9.73397e-06, 1.33719e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (50.914, 0.9, 1.80518),  # 1
        (18.815, 4.38, 1.60311),
        (-62.375, 0.2, None),
        (14.3, 2.5, 1.6968),
        (33.778, d5, None),  # 5
        (33.778, 0.6, 1.7725),
        (4.871, 2.38, None),
        (-6.1, 0.8, 1.66547),
        (7.007, 1.68, 1.80518),
        (-53.117, d10, None),  # 10
        (9.271, 4.26, 1.66547),
        (-17.003, 0.1, None),
        (7.638, 2.81, 1.51633),
        (171.455, 0.6, 1.84666),
        (5.623, d15, None),  # 15
        (7.94, 2.65, 1.5145),
        (-35.233, d17, None),
        (INF, 4.3, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978152A/example-5")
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
out["fw_f1"] = None  # this program cannot calculate it
out["fw_f2"] = None  # this program cannot calculate it
out["fw_f3"] = None  # this program cannot calculate it
out["fw_f4"] = None  # this program cannot calculate it
print(json.dumps(out))
