"""Zoom lens, 8 elements, 39.3 to 111 mm, f/4.76 to 10.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15
    1: (13.16, 9.208833),
    2: (5.7, 36.059711),
    3: (2.18, 71.820514),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.016, -0.000109991, -8.68354e-07, 6.2532e-09, -2.59077e-10, 2.64658e-12),
    9: (309.034, 6.5767e-05, 1.96727e-07, 1.15175e-08, -1.69765e-10, 1.10705e-12),
}  # fmt: skip


def rows(d8, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (700.0, 1.26, 1.7),  # 1
        (53.401, 0.5, None),
        (27.738, 2.0, 1.52542),
        (25.693, 3.2, None),
        (54.469, 2.1, 1.62004),  # 5
        (14.395, 7.41, 1.56384),
        (-14.395, 1.0, None),
        (INF, d8, None),
        (-163.797, 0.24, 1.5254),
        (-497.273, 1.49, 1.60738),  # 10
        (28.374, 0.25, None),
        (26.214, 3.73, 1.54814),
        (-54.731, 4.63, None),
        (-10.854, 1.53, 1.6968),
        (-46.324, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-1")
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
