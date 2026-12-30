"""Zoom lens, 10 elements, 7.68 to 37.44 mm, f/2.8 to 4.22. Optiland 0.7.1.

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
    1: (0.8, 23.29, 7.67, 1.56),
    2: (14.6, 9.33, 8.18, 4.11),
    3: (24.11, 1.5, 16.13, 3.27),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-1.4817, 0.00017947, 2.4308e-06, -2.1403e-08),
    12: (-16.8224, 8.3493e-05, 2.4324e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (46.354, 1.0, 1.84666),  # 1
        (29.847, 3.71, 1.72916),
        (-435.042, d3, None),
        (132.877, 0.85, 1.883),
        (9.672, 2.0, None),  # 5
        (44.5, 0.8, 1.72916),
        (15.195, 1.2, None),
        (12.581, 2.2, 1.84666),
        (30.232, d9, None),
        (INF, 1.0, None),  # 10
        (8.374, 2.3, 1.6935),
        (-50.76, 0.1, None),
        (6.725, 2.5, 1.497),
        (13.421, 0.01, 1.56384),
        (13.421, 0.8, 1.84666),  # 15
        (4.3, d16, None),
        (13.192, 2.25, 1.51823),
        (-135.47, d18, None),
        (INF, 0.95, 1.54771),
        (INF, 0.6, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.94, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7283310B2/example-9")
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
