"""Zoom lens, 15 elements, 1 to 9.09 mm, f/1.89 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17
    1: (0.163, 3.231, 1.068, 0.121),
    2: (2.383, 1.011, 0.329, 0.86),
    3: (3.183, 0.211, 0.945, 0.243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.0151972, -0.003311, 0.0, 0.0),
    14: (0.0, -0.0200864, 0.0052417, -0.00643987, 0.00392173),
    22: (0.0, -0.0124986, 0.00315251, -0.00115177, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d17):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (11.80634, 0.154236, 1.84666),  # 1
        (4.00084, 0.620355, 1.497),
        (-21.42169, 0.034275, None),
        (4.12881, 0.470523, 1.883),
        (29.05648, d5, None),  # 5
        (29.05648, 0.077118, 1.883),
        (1.86982, 0.308472, None),
        (-2.02268, 0.077118, 1.883),
        (1.83873, 0.248372, 1.94595),
        (INF, d10, None),  # 10
        (INF, 0.224499, None),
        (2.74786, 0.338531, 1.58313),
        (-8.23034, d13, None),
        (4.43587, 0.226933, 1.6935),
        (-148.10278, 0.085687, 1.80518),  # 15
        (2.92765, 0.340279, 1.62041),
        (-2.92765, d17, None),
        (15.5408, 0.085687, 1.8042),
        (1.93642, 0.268834, None),
        (-3.17313, 0.085687, 1.6968),  # 20
        (INF, 0.119961, None),
        (3.28811, 0.521678, 1.76802),
        (-2.43795, 0.119961, 1.84666),
        (-4.95573, 0.171373, None),
        (5.40931, 0.271353, 1.6968),  # 25
        (-10.87145, 1.296543, None),
        (INF, 0.073691, 1.5168),
        (INF, 0.171373, None),
        (INF, 0.191938, 1.55232),
        (INF, 0.171373, None),  # 30
        (INF, 0.085687, 1.5168),
        (INF, 0.137, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7525729B2/table-4")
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
