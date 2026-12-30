"""Zoom lens, 7 elements, 28.84 to 82.5 mm, f/4 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d11, d13
    1: (8.0, 1.81, 2.2, 17.5, 7.638772),
    2: (11.03, 4.98, 3.83, 2.3, 43.790437),
    3: (0.8, 6.63, 8.79, 1.11, 69.451603),
}

ASPHERES = {  # surface: K, A4, A6
    8: (5.582, -3.622e-06, 6.476e-08),
    11: (-1.859, -4.28e-05, 3.515e-10),
    12: (1.069, 1.488e-05, 1.182e-08),
}  # fmt: skip


def rows(d3, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-123.61, 1.1, 1.48749),  # 1
        (22.07, 2.0, 1.69895),
        (24.81, d3, None),
        (14.41, 1.1, 1.84666),
        (14.12, 2.3, 1.48749),  # 5
        (-97.46, d6, None),
        (INF, 3.5, None),
        (-20.74, 3.7, 1.80518),
        (-80.11, d9, None),
        (807.66, 5.0, 1.6968),  # 10
        (-15.6, d11, None),
        (-23.37, 1.8, 1.51633),
        (113.71, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-34")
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
