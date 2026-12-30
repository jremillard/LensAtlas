"""Zoom lens, 11 elements, 28.9 to 77.37 mm, f/3.3 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d18, d19, d23
    1: (32.5, 0.5, 1.0, 2.5, 37.74902),
    2: (11.58, 0.5, 8.49, 12.64, 37.77665),
    3: (1.44, 0.5, 21.5, 22.5, 37.82645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -8.395e-06, 2.51e-08, -9.796e-11, 1.624e-13),
}  # fmt: skip


def rows(d8, d15, d18, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (143.37, 3.8, 1.60311),  # 1
        (-1223.08, 0.2, None),
        (74.35, 1.5, 1.8061),
        (19.28, 9.2, None),
        (-347.13, 1.3, 1.713),  # 5
        (40.29, 0.2, None),
        (29.0, 5.1, 1.80518),
        (128.02, d8, None),
        (32.92, 3.0, 1.7725),
        (875.99, 0.2, None),  # 10
        (14.97, 3.5, 1.8061),
        (32.28, 1.3, None),
        (50.11, 1.3, 1.80518),
        (11.87, 3.5, None),
        (INF, d15, None),  # 15
        (38.5, 1.0, 1.76182),
        (19.03, 2.8, 1.60562),
        (-114.07, d18, None),
        (INF, d19, None),
        (-43.56, 1.3, 1.834),  # 20
        (77.98, 1.5, None),
        (58.24, 7.0, 1.60342),
        (-29.05, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991091A/example-1")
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
