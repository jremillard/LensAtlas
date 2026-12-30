"""Zoom lens, 7 elements, 4.52231 to 12.89211 mm, f/2.6761 to 4.5057. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.90902, 2.53628, 0.92173),
    2: (4.75984, 8.06111, 0.58219),
    3: (1.5, 12.76886, 0.99073),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00071677, 8.7136e-06, -2.1419e-06),
    6: (0.0, -0.00098304, 3.1379e-05, -1.0946e-05),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (74.853, 0.7, 1.7432),  # 1
        (4.9774, 2.0, None),
        (7.951, 1.8, 1.84666),
        (13.031, d4, None),
        (INF, 1.2, None),  # 5
        (3.7607, 2.0, 1.8061),
        (10.0, 0.7, 1.84666),
        (3.0755, 0.4, None),
        (7.5308, 0.7, 1.8061),
        (5.0, 1.3, 1.6935),  # 10
        (-28.2295, d11, None),
        (21.7265, 1.8, 1.48749),
        (-13.6621, d13, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2103, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809879B2/example-2")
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
