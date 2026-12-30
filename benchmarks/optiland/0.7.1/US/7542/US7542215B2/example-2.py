"""Zoom lens, 5 elements, 6.2 to 17.5 mm, f/3 to 5.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (12.32519, 9.05248, 0.645032),
    2: (5.88179, 11.56102, 0.64517),
    3: (0.34771, 17.64232, 0.645662),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8924, 0.00059039, 2.6928e-06, 2.5233e-07, -2.8542e-09),
    6: (68.7065, 0.0022355, -3.1159e-05, 1e-14, 1e-16),
    10: (1.709, 0.00040791, 4.5789e-05, 7.9221e-06, 1e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (34.0066, 1.0, 1.85135),  # 1
        (4.6337, 1.5818, None),
        (7.2587, 1.6, 1.84666),
        (15.2731, d4, None),
        (4.8102, 1.9, 1.6935),  # 5
        (-50.9451, 0.5, None),
        (829.9079, 0.8, 1.84666),
        (5.3589, 0.45, None),
        (-31.7966, 1.0, 1.73077),
        (-6.327, d10, None),  # 10
        (INF, 0.6, 1.5168),
        (INF, 0.4, None),
        (INF, 0.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542215B2/example-2")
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
