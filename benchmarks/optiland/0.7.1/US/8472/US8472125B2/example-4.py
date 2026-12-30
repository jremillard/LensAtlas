"""Zoom lens, 5 elements, 3.523 to 9.646 mm, f/4.16 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (4.419, 0.51, 0.311),
    2: (1.623, 0.797, 2.804),
    3: (0.432, 1.339, 3.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00271623, -0.000109201, -3.5136e-06, 3.7138e-07),
    2: (0.0, 0.00304603, -4.92241e-05, 0.000149656, -3.94034e-05),
    3: (0.0, -0.00108838, 0.000729077, -0.000298727, 0.000121046),
    4: (0.0, 0.00864007, 0.000145506, 0.000364774, 8.58387e-05),
    6: (0.0, -0.0289966, -0.0202397, 0.00249041, -0.0137424),
    7: (0.0, -0.0293127, -0.0108407, 0.0030161, -0.00361399),
    8: (0.0, -0.000929677, 0.0202667, 0.00470282, -0.00142172),
    9: (0.0, -0.00131371, 0.0111398, -0.00235122, 0.000157976),
    10: (0.0, -0.0047975, 0.000450956, -2.20297e-05, 5.22302e-07),
    11: (0.0, -0.00142619, -4.92437e-05, 1.16658e-05, -6.1244e-07),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (15.9658, 0.7, 1.74944),  # 1
        (2.4449, d2, None),
        (2.3564, 1.3412, 1.61286),
        (-98.1335, 0.6775, None),
        (INF, 0.4662, None),  # 5
        (11.2224, 1.1538, 1.54969),
        (-2.4396, d7, None),
        (-1.5846, 0.6, 1.82114),
        (-14.6529, 1.5229, None),
        (12.3935, 1.6097, 1.82114),  # 10
        (-13.2328, d11, None),
        (INF, 0.3, 1.5168),
        (INF, 0.3, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8472125B2/example-4")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
