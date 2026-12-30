"""Projection zoom lens, 15 elements, 9.77 to 12.7 mm, f/1.7 to 1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 0.49  # no value depends on it

POSITIONS = {  # d10, d14, d18, d26, d30
    1: (21.906, 8.857, 9.373, 0.5, -0.02495487),
    2: (16.452, 12.047, 5.905, 6.236, -0.0710089),
    3: (12.181, 15.868, 1.0, 11.594, -0.1170593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 7.7372868e-06, -5.284108e-09, 3.4205977e-12, -1.2503911e-15, 2.442381e-19),
    2: (0.0, 4.1677379e-06, -3.7306393e-09, -2.0495206e-12, 2.2969719e-15, -5.5992772e-19),
    9: (0.0, -2.5830702e-05, 3.4050162e-08, -2.9149668e-11, 1.4327304e-14, 1.9470022e-17),
    10: (0.0, -2.8375183e-05, 3.4221005e-08, -2.05353e-11, -4.2708917e-14, 1.0059607e-16),
}  # fmt: skip


def rows(d10, d14, d18, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (230.9465, 5.8, 1.491),  # 1
        (54.0935, 17.259, None),
        (238.4338, 1.64, 1.79952),
        (21.7971, 13.071, None),
        (-53.0745, 1.672, 1.48749),  # 5
        (48.1734, 4.756, None),
        (202.1564, 4.723, 1.834),
        (-77.3787, 1.997, None),
        (49.0895, 3.4, 1.491),
        (33.8425, d10, None),  # 10
        (50.7372, 4.558, 1.71747),
        (-117.0663, 0.419, None),
        (45.6639, 2.416, 1.71514),
        (130.259, d14, None),
        (-131.4544, 1.4, 1.71409),  # 15
        (19.9216, 0.5, None),
        (20.6205, 5.803, 1.48527),
        (-89.2866, d18, None),
        (33.6368, 1.14, 1.80518),
        (22.007, 1.452, None),  # 20
        (99.7417, 8.158, 1.48749),
        (-14.6961, 2.08, 1.834),
        (66.137, 4.59, 1.497),
        (-34.7339, 0.2, None),
        (121.328, 8.135, 1.497),  # 25
        (-24.1755, d26, None),
        (56.2265, 4.388, 1.80497),
        (-200.5265, 12.74, None),
        (INF, 25.5, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228613B2/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
