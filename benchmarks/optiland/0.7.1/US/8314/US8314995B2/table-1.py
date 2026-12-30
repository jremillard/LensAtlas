"""Zoom lens, 6 elements, 3 to 8.55 mm, f/3.5 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.15  # no value depends on it

POSITIONS = {  # d8, d12, d14
    1: (7.467, 2.0, 1.756),
    2: (3.934, 6.487, 0.802),
    3: (0.199, 2.979, 8.044),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0011894, -6.4623e-06, -1.6614e-05),
    9: (0.0, -0.0024657, -0.00027308, -0.00013194),
    10: (0.0, 0.0074043, -0.0026441, 5.0486e-05),
    11: (0.0, 0.0014645, -0.0032565, -0.0001887),
    12: (0.0, 0.00033898, -0.00089082, -0.00013632),
    13: (0.0, -0.0016818, -0.00013073, 1.4445e-05),
    14: (0.0, -0.0017021, -0.00017383, 1.6983e-05),
}  # fmt: skip


def rows(d8, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.5, 1.58913),  # 1
        (3.45, 1.223, None),
        (INF, 4.303, 1.744),
        (INF, 0.038, None),
        (-56.809, 0.5, 1.7725),  # 5
        (9.624, 0.1, None),
        (7.518, 0.998, 1.84666),
        (27.936, d8, None),
        (3.652, 2.538, 1.497),
        (-4.384, 0.512, None),  # 10
        (-98.729, 0.626, 1.60641),
        (4.811, d12, None),
        (INF, 1.03, 1.54358),
        (-11.83, d14, None),
        (INF, 4.0, 1.744),  # 15
        (INF, 0.2, None),
        (INF, 0.5, 1.5168),
        (INF, 0.2, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8314995B2/table-1")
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
