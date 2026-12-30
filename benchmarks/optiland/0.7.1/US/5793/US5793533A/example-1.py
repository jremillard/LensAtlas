"""Zoom lens, 9 elements, 39.3 to 111 mm, f/4 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.14, 13.88, 11.17),
    2: (8.6, 8.41, 25.07),
    3: (14.88, 2.67, 57.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 6.30085e-05, -5.16754e-08, 1.05593e-09, 0.0),
    13: (-1.0, 5.39342e-05, 9.9159e-08, -1.42415e-09, 3.46817e-11),
    14: (0.0, -1.51596e-05, -1.38459e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-31.706, 1.3, 1.84666),  # 1
        (-44.598, 0.1, None),
        (31.662, 3.3, 1.48749),
        (-58.132, d4, None),
        (-16.515, 1.4, 1.7859),  # 5
        (16.671, 1.94, 1.80518),
        (65.423, 0.2, None),
        (23.2, 1.4, 1.62004),
        (9.551, 3.67, 1.58913),
        (-85.422, 0.2, None),  # 10
        (53.188, 2.93, 1.58913),
        (-17.646, d12, None),
        (-248.492, 2.86, 1.58547),
        (-32.136, 3.32, None),
        (-11.512, 1.5, 1.7725),  # 15
        (-318.112, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793533A/example-1")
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
