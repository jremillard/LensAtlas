"""Zoom lens, 8 elements, 36 to 102 mm, f/2.8 to 5.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d11, d15
    1: (4.058, 2.403, 14.751, 6.999945),
    2: (16.507, 2.499, 7.246, 23.390788),
    3: (21.599, 1.577, 2.0, 51.930737),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 5.7418e-05, -6.7859e-08, -1.0151e-10, 2.9139e-11),
    12: (0.0, 2.3518e-05, 4.9365e-08, -2.9602e-10, 6.5842e-12),
}  # fmt: skip


def rows(d4, d8, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (24.8425, 1.5, 1.80518),  # 1
        (18.5265, 0.15, None),
        (17.9785, 3.2, 1.6968),
        (37.519, d4, None),
        (-22.6604, 1.4709, 1.8044),  # 5
        (20.0538, 2.2, 1.84666),
        (-497.457, 1.0, None),
        (INF, d8, None),
        (15.7649, 2.3318, 1.80518),
        (9.3315, 6.0106, 1.617),  # 10
        (-23.6475, d11, None),
        (-21.3076, 3.0, 1.84666),
        (-15.8954, 2.0, None),
        (-12.7239, 1.4, 1.6968),
        (-643.9197, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272566A/example-6")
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
