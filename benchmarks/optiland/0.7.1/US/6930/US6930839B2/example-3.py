"""Zoom lens, 5 elements, 6 to 17.3 mm, f/2.95 to 3.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d2, d7, d9, d11, d13
    1: (28.005, 4.9, 0.8, 0.8, 1.00301),
    2: (8.738, 5.414, 2.578, 2.807, 1.004557),
    3: (1.125, 4.248, 8.087, 1.046, 1.004778),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00015783, 2.9784e-06, -8.3049e-08, 6.9898e-10),
    2: (0.0, -0.00037748, 4.6708e-06, -3.3213e-07, 3.0433e-09),
    6: (0.0, -0.0036757, 0.00036847, -1.0565e-05, -2.0504e-06),
    7: (0.0, -0.0021103, 0.00046641, -2.624e-05, 0.0),
    10: (0.0, -0.0057224, -6.2282e-06, 4.6111e-06, -3.9249e-07),
    11: (0.0, -0.0081522, 0.00016684, -5.3316e-06, 0.0),
}  # fmt: skip


def rows(d2, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (72.689, 1.2, 1.4931),  # 1
        (8.018, d2, None),
        (5.404, 2.577, 1.70206),
        (-4231.909, 0.9, None),
        (INF, 1.271, None),  # 5
        (-10.108, 0.8, 1.84666),
        (19.972, d7, None),
        (12.483, 2.589, 1.69005),
        (-18.055, d9, None),
        (7.794, 1.157, 1.80518),  # 10
        (5.486, d11, None),
        (INF, 2.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6930839B2/example-3")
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
