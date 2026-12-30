"""Zoom lens, 4 elements, 2.6 to 7.6 mm, f/2.11 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (7.362, 0.8, 0.3642791),
    2: (2.1, 2.701, 0.3790568),
    3: (0.5, 4.446, 0.3275602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0052542, -0.00030297, 5.3519e-06, 3.333e-09),
    2: (0.0, 0.0036481, 0.00063853, -0.00013617, 4.1867e-06),
    4: (0.0, -0.0027822, -0.00018371, 1.56e-05, -9.7961e-06),
    5: (0.0, 0.012239, -0.04164, 0.074534, -0.046732),
    6: (0.0, -0.025633, 0.0056552, -0.0033719, 0.00061951),
    7: (0.0, -0.018834, -0.0010378, -0.00063473, 0.00020297),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-2882.841, 0.9, 1.522),  # 1
        (3.64, d2, None),
        (INF, 0.2, None),
        (3.011, 4.82, 1.6283),
        (-17.224, d5, None),  # 5
        (5.25, 0.9, 1.522),
        (7.217, 0.153, None),
        (INF, 2.0, 1.5168),
        (INF, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621642B2/example-4")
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
