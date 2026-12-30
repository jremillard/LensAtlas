"""Zoom lens, 17 elements, 18.5 to 68.9 mm, f/3.6 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d19, d22, d29
    1: (2.44, 16.33, 1.93, 13.29, 39.007689),
    2: (13.41, 7.08, 9.34, 5.88, 46.414789),
    3: (30.91, 2.0, 14.17, 1.04, 51.236201),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 7.9215e-06, -2.5717e-08, -2.107e-11, 3.3289e-14),
}  # fmt: skip


def rows(d5, d14, d19, d22, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (284.1586, 1.8, 1.80518),  # 1
        (68.8089, 7.15, 1.6516),
        (-328.3989, 0.1, None),
        (47.8822, 4.8, 1.804),
        (106.2469, d5, None),  # 5
        (88.4245, 0.05, 1.55389),
        (82.4371, 1.2, 1.804),
        (12.3994, 5.55, None),
        (-36.9229, 1.0, 1.804),
        (28.8217, 0.1, None),  # 10
        (23.3428, 4.5, 1.80518),
        (-83.4963, 0.6, None),
        (-40.661, 1.8, 1.7725),
        (-58.6668, d14, None),
        (62.8676, 3.05, 1.5168),  # 15
        (-14.2857, 0.8, 1.80518),
        (-22.4038, 0.1, None),
        (28.5651, 3.1, 1.5168),
        (151.4959, d19, None),
        (-58.9618, 3.35, 1.7552),  # 20
        (-14.0975, 0.8, 1.804),
        (95.9452, d22, None),
        (181.0203, 0.8, 1.7725),
        (58.9407, 1.05, None),
        (393.2129, 4.55, 1.60311),  # 25
        (-25.9096, 0.1, None),
        (59.1555, 6.65, 1.6516),
        (-23.7409, 1.0, 1.84666),
        (-91.895, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133213B2/example-5")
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
