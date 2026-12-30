"""Zoom lens, 7 elements, 5.85 to 16.5 mm, f/2.72 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (14.546, 4.6306, 1.159476),
    2: (10.6063, 6.7634, 1.05612),
    3: (2.8148, 17.6239, 0.894594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.6716, -4.722e-05, -5.3446e-06, 3.4442e-07, -7.9591e-09),
    15: (-1.0, -0.00074874, 1.8052e-05, -9.0479e-07, 1.8043e-08),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (51.5415, 1.59, 1.834),  # 1
        (9.1437, 2.0, None),
        (-34.7858, 1.09, 1.804),
        (12.9922, 1.0, None),
        (14.2095, 2.5, 1.80518),  # 5
        (-65.2003, d6, None),
        (INF, 0.4, None),
        (11.1099, 3.0, 1.58913),
        (-18.5397, 0.1, None),
        (7.2938, 2.5, 1.74399),  # 10
        (-9.1514, 1.5, 1.7215),
        (4.0867, 1.14, None),
        (INF, d13, None),
        (900.2833, 2.5, 1.58913),
        (-8.8221, 0.6, None),  # 15
        (INF, 2.3, 1.54437),
        (INF, 0.33, None),
        (INF, 0.6, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453647B2/example-2-zoom-lens-a")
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
