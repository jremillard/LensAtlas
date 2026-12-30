"""Zoom lens, 10 elements, 7.62 to 37.27 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (0.8, 23.6, 7.7, 1.37),
    2: (12.885, 8.55, 8.62, 4.07),
    3: (23.456, 1.5, 16.37, 2.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-1.7632, 0.00020904, 1.3037e-06, -2.7669e-08),
    12: (-11.2945, 7.5754e-05, 1.3305e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (45.547, 1.0, 1.84666),  # 1
        (28.125, 3.74, 1.741),
        (-515.323, d3, None),
        (113.058, 0.85, 1.883),
        (9.726, 2.1, None),  # 5
        (49.992, 0.8, 1.72916),
        (15.477, 1.2, None),
        (12.924, 2.2, 1.84666),
        (31.975, d9, None),
        (INF, 1.0, None),  # 10
        (8.72, 2.3, 1.6935),
        (-50.924, 0.1, None),
        (6.499, 2.5, 1.497),
        (12.219, 0.01, 1.56384),
        (12.219, 0.8, 1.84666),  # 15
        (4.3, d16, None),
        (10.928, 2.2, 1.48749),
        (112.609, d18, None),
        (INF, 0.95, 1.54771),
        (INF, 0.6, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7283310B2/example-7")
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
