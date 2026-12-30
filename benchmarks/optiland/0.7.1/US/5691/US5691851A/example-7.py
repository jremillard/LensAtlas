"""Zoom lens, 13 elements, 30 to 100 mm, f/3.6 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d5, d10, d19, d23
    1: (1.5, 5.91, 2.58, 13.77, 5.476571),
    2: (1.59, 5.83, 14.76, 5.15, 24.15571),
    3: (6.33, 1.08, 27.74, 1.23, 49.25038),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.676, 1.7138e-05, 7.38e-08, -1.15e-09),
    22: (0.0, 1.69e-05, 3.53e-08, -1.8e-10),
}  # fmt: skip


def rows(d3, d5, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-228.47, 2.0, 1.80518),  # 1
        (-61.62, 1.2, 1.6968),
        (60.27, d3, None),
        (300.46, 1.3, 1.65844),
        (47.91, d5, None),  # 5
        (32.9, 1.0, 1.84666),
        (22.76, 3.2, 1.48749),
        (-264.26, 0.3, None),
        (34.66, 2.5, 1.60311),
        (-148.49, d10, None),  # 10
        (INF, 1.7, None),
        (-18.05, 0.87, 1.64769),
        (-63.03, 2.0, None),
        (-167.3, 0.7, 1.48749),
        (46.92, 1.8, 1.84666),  # 15
        (-49.81, 5.17, None),
        (36.08, 1.1, 1.84666),
        (14.3, 5.6, 1.58313),
        (-24.31, d19, None),
        (-19.49, 3.6, 1.84666),  # 20
        (-16.47, 4.5, None),
        (-16.05, 1.5, 1.7725),
        (185.92, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-7")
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
