"""Zoom lens, 5 elements, 5.5 to 16 mm, f/2.92 to 4.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (15.33691, 6.92749, 1.433253),
    2: (5.9722, 9.66744, 1.433459),
    3: (0.74113, 14.11985, 1.433911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7005, 0.00027988, 4.5251e-07, 1.2038e-07, -2.6493e-09),
    7: (69.0, 0.00033103, 6.8125e-05, 9.4193e-07, -2.762e-08),
    10: (-93.7552, 0.0020634, 0.00042137, -1.5158e-05, 6.9094e-06),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (38.5603, 1.0, 1.8361),  # 1
        (4.7895, 1.5652, None),
        (7.6599, 1.6, 1.84666),
        (17.6635, d4, None),
        (4.3651, 1.8, 1.755),  # 5
        (90.0, 0.1175, None),
        (-30.7854, 1.0, 1.82114),
        (8.0018, 0.5302, None),
        (20.7522, 1.1, 1.62263),
        (-21.2884, d10, None),  # 10
        (INF, 0.6, 1.5168),
        (INF, 0.4, None),
        (INF, 0.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667900B2/table-1")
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
