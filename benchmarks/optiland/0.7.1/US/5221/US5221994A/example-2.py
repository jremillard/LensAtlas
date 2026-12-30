"""Zoom lens, 12 elements, 1 to 9.5 mm, f/1.8 to 2.77. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d20, d22
    1: (0.13, 3.22, 1.09, 0.82, 0.8406431),
    2: (1.95, 1.4, 0.56, 1.35, 0.8488443),
    3: (3.17, 0.18, 1.32, 0.59, 0.8572487),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01569, 0.007223, -0.003273),
}  # fmt: skip


def rows(d5, d10, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (5.667, 0.163, 1.80518),  # 1
        (3.283, 1.09, 1.58913),
        (-19.526, 0.032, None),
        (2.877, 0.327, 1.6223),
        (4.255, d5, None),  # 5
        (3.424, 0.098, 1.883),
        (1.052, 0.589, None),
        (-1.325, 0.082, 1.51823),
        (1.727, 0.295, 1.84666),
        (24.237, d10, None),  # 10
        (INF, 0.245, None),
        (2.575, 0.623, 1.58313),
        (-2.496, 0.037, None),
        (-2.186, 0.114, 1.7859),
        (-4.754, d15, None),  # 15
        (4.095, 0.114, 1.84666),
        (1.566, 0.623, 1.5231),
        (-2.926, 0.024, None),
        (3.008, 0.278, 1.51633),
        (9.745, d20, None),  # 20
        (INF, 0.819, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5221994A/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
