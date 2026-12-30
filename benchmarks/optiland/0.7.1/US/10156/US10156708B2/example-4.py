"""Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d16
    1: (12.521, 1.0),
    2: (6.262, 3.598),
    3: (1.047, 6.197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.2692e-06, -3.1379e-08, 7.134e-11, 0.0, 0.0),
    2: (-0.4943, -3.8315e-06, -7.8162e-08, -1.5588e-11, 2.3954e-13, 0.0),
    10: (-3.6972, 0.00021313, -2.9179e-06, 1.7048e-08, -1.3996e-10, 8.0145e-13),
    11: (-7.1228, 0.00031121, -2.2787e-06, 6.8914e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (39.246, 2.2, 1.53116),  # 1
        (17.782, 6.747, None),
        (-63.838, 1.5, 1.801),
        (27.213, 6.296, None),
        (49.049, 5.2, 1.72825),  # 5
        (-74.58, d6, None),
        (23.537, 4.6, 1.63854),
        (-1900.229, 13.039, None),
        (INF, 2.8, None),
        (-12.005, 1.2, 1.8322),  # 10
        (-18.458, 1.474, None),
        (-14.9, 1.3, 1.76182),
        (-135.656, 4.8, 1.59522),
        (-15.82, 0.2, None),
        (208.758, 7.2, 1.497),  # 15
        (-19.13, d16, None),
        (53.418, 3.8, 1.62041),
        (-2354.845, 6.0, None),
        (INF, 25.75, 1.5168),
        (INF, 3.35, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10156708B2/example-4")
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
