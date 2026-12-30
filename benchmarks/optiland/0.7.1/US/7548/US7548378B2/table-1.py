"""Zoom projection lens, 15 elements, 15.9 to 30.79 mm, f/2.29 to 3.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d15, d26, d30
    1: (1.31, 4.49, 25.7, 34.0, 0.5107504),
    2: (6.55, 3.88, 12.02, 43.04, 0.5293556),
    3: (4.05, 3.5, 0.81, 57.14, 0.5485576),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.104, 4.0249e-05, -1.1215e-07, 1.36182e-09, -8.48919e-12, 2.81461e-14),
    21: (19.294, 2.01995e-05, 1.93143e-09, 1.27263e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d15, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (114.271, 2.2, 1.48749),  # 1
        (INF, d2, None),
        (93.412, 2.0, 1.8061),
        (14.595, 5.65, None),
        (-28.314, 1.96, 1.834),  # 5
        (48.383, 4.89, 1.69895),
        (-21.672, 1.24, None),
        (-14.846, 1.5, 1.7859),
        (-38.848, 0.2, None),
        (INF, 2.69, 1.68893),  # 10
        (-33.689, d11, None),
        (-15.387, 1.4, 1.51823),
        (-22.337, 0.2, None),
        (INF, 2.09, 1.56883),
        (-62.311, d15, None),  # 15
        (28.433, 5.5, 1.497),
        (-57.785, 0.24, None),
        (62.421, 2.5, 1.48749),
        (757.773, 5.77, None),
        (-29.495, 4.8, 1.8061),  # 20
        (-81.841, 6.23, None),
        (-118.782, 3.09, 1.67003),
        (-29.877, 0.2, None),
        (195.066, 1.4, 1.834),
        (20.006, 7.06, 1.497),  # 25
        (-38.261, d26, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (INF, 3.0, 1.48745),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548378B2/table-1")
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
