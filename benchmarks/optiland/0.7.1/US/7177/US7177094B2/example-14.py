"""Zoom lens, 10 elements, 2.50881 to 7.49747 mm, f/2.6859 to 4.5092. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.13  # no value depends on it

POSITIONS = {  # d9, d15, d17
    1: (11.53831, 1.10008, 1.0863),
    2: (5.32706, 4.40521, 4.0001),
    3: (0.89925, 1.29951, 11.52593),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0013839, -4.9944e-06, -3.2538e-06),
    11: (0.0, -0.001193, -2.3404e-05, -8.1742e-06),
    19: (0.0, -0.00013986, -0.00015479, 1.5996e-05),
}  # fmt: skip


def rows(d9, d15, d17):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (69.3459, 0.7, 1.8061),  # 1
        (4.6083, 1.7, None),
        (INF, 6.8, 1.8061),
        (INF, 0.15, None),
        (54.82, 2.2, 1.71736),  # 5
        (-8.5, 0.7, 1.8061),
        (8.4123, 0.35, None),
        (8.8098, 1.4, 1.71736),
        (131.4438, d9, None),
        (INF, 0.0, None),  # 10
        (3.6905, 1.8, 1.6935),
        (6.9, 0.7, 1.84666),
        (3.5205, 0.6, None),
        (41.406, 1.5, 1.48749),
        (-7.873, d15, None),  # 15
        (7.3983, 1.4, 1.48749),
        (22.6658, d17, None),
        (INF, 4.0, None),
        (8.8186, 1.8, 1.6935),
        (-6.0, 0.7, 1.84666),  # 20
        (24.3642, 0.7, None),
        (INF, 0.6, 1.51633),
        (INF, 1.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7177094B2/example-14")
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
