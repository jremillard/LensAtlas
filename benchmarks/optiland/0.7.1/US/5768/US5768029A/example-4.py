"""Zoom lens, 11 elements, 25.4 to 106.9 mm, f/4.5 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d18, d22
    1: (1.0, 21.2889, 5.9891, 34.854),
    2: (13.9486, 9.6535, 2.6387, 49.843),
    3: (30.7176, 1.5, 1.0, 61.773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 8.3634e-06, 1.1592e-08, 6.8945e-11, 4.7517e-13),
    21: (0.0, -5.2001e-05, -1.5982e-07, 4.3993e-11, -1.5466e-14),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (247.0706, 2.4, 1.80518),  # 1
        (74.0393, 4.216, 1.48749),
        (-184.0125, 0.2, None),
        (49.0559, 3.154, 1.72916),
        (166.3259, d5, None),  # 5
        (407.8742, 1.5, 1.7725),
        (16.0577, 5.394, None),
        (-28.1958, 1.2, 1.7725),
        (54.9009, 0.2, None),
        (37.5539, 2.873, 1.84666),  # 10
        (-78.6995, d11, None),
        (INF, 0.8, None),
        (38.1316, 2.511, 1.56016),
        (-103.8484, 0.2, None),
        (22.4272, 2.68, 1.48749),  # 15
        (431.8811, 2.118, None),
        (-26.4421, 1.2, 1.80518),
        (-192.5764, d18, None),
        (31.9279, 3.431, 1.60311),
        (-36.801, 7.027, None),  # 20
        (INF, 1.212, 1.79952),
        (43.9262, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5768029A/example-4")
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
