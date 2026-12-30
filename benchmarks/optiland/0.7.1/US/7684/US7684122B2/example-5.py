"""Zoom lens, 12 elements, 5.07 to 17.4 mm, f/3.6 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d12, d15, d18
    1: (0.6, 10.36, 6.08, 1.51),
    2: (6.48, 4.48, 4.2, 3.39),
    3: (10.46, 0.5, 2.05, 5.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000123512, -4.41841e-06, 3.03797e-08, 0.0),
    6: (0.0, -1.72818e-05, -2.60801e-06, 5.02193e-08, -9.33953e-10),
    7: (0.0, 7.80624e-05, -2.76628e-06, 5.81944e-08, -9.20345e-10),
    13: (0.0, -9.9367e-05, -7.03744e-05, 1.45518e-05, -8.56945e-07),
    14: (0.0, 0.000129919, -8.3734e-05, 1.79486e-05, -1.09991e-06),
    16: (0.0, -0.000302414, -2.41845e-05, 3.70554e-06, -1.8304e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (235.816, 0.8, 2.00069),  # 1
        (11.909, 0.1, 1.63494),
        (11.778, 1.84, None),
        (INF, 8.4, 1.90366),
        (INF, 0.3, None),  # 5
        (13.202, 2.61, 1.80139),
        (-31.571, d7, None),
        (262.366, 0.5, 1.883),
        (7.42, 1.2, None),
        (-14.068, 0.45, 1.883),  # 10
        (8.001, 1.25, 1.92286),
        (-83.756, d12, None),
        (9.09, 1.55, 1.6779),
        (-82.61, 1.0, None),
        (INF, d15, None),  # 15
        (9.328, 2.65, 1.62299),
        (-6.373, 0.54, 1.92286),
        (-11.361, d18, None),
        (-26.951, 0.5, 2.0033),
        (4.534, 3.37, 1.51633),  # 20
        (237.231, 0.93, None),
        (12.843, 1.79, 1.84666),
        (31.743, 3.19, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, 0.37, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7684122B2/example-5")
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
