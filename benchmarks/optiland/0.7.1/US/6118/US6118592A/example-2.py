"""Zoom lens, 11 elements, 5.1 to 49 mm, f/3 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d22
    1: (0.5, 4.405, 4.157, 1.253, 4.187455),
    2: (9.373, 3.462, 0.27, 1.096, 9.031863),
    3: (17.673, 0.405, 0.27, 0.25, 10.637954),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.000441, -0.00014918, -1.1725e-05, 0.0),
    11: (0.0, -0.0005958, -6.7687e-05, -1.8862e-05, 0.0),
    13: (0.0, -0.0026134, -2.7543e-05, 2.1388e-06, -1.8519e-08),
    19: (0.0, 0.0036437, 0.00021687, -2.6846e-05, 0.0),
    20: (0.0, 0.0038588, 0.00041681, -3.5432e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.066, 0.5, 1.84666),  # 1
        (17.952, 2.463, 1.48749),
        (-195.422, 0.303, None),
        (18.774, 1.359, 1.618),
        (44.271, d5, None),  # 5
        (10.43, 0.45, 1.6968),
        (3.979, 3.032, None),
        (-7.126, 0.45, 1.6968),
        (7.367, 0.116, None),
        (7.145, 0.79, 1.84666),  # 10
        (58.141, d11, None),
        (INF, d12, None),
        (7.538, 1.794, 1.54681),
        (-8.295, 0.085, None),
        (14.723, 0.4, 1.84666),  # 15
        (5.62, 0.191, None),
        (5.326, 1.964, 1.48749),
        (-7.077, d18, None),
        (11.982, 0.45, 1.7725),
        (4.112, 3.875, None),  # 20
        (5.667, 1.143, 1.50553),
        (9.421, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6118592A/example-2")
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
