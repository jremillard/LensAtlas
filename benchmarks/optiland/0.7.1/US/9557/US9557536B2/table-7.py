"""Zoom lens, 9 elements, 4.00 to 11.40 mm, f/2.88 to 5.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.2  # no value depends on it

POSITIONS = {  # d7, d12, d14
    1: (6.922, 2.448, 1.46),
    2: (3.575, 2.674, 4.581),
    3: (0.25, 4.378, 6.202),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    9: (0.0, 0.0, -0.00082229, 0.0, 0.0001321, 0.0, -6.9276e-05, 0.0, 1.6105e-05, 0.0, -1.3852e-06, 0.0, 0.0),
    12: (0.0, 0.0, 0.0018236, 0.0, -0.00012125, 0.0, 4.7657e-05, 0.0, -1.2781e-05, 0.0, 1.5336e-06, 0.0, 0.0),
    13: (0.0, -0.012209, 0.051245, -0.077423, 0.049824, 0.0, -0.012798, 0.0, 0.0032326, 0.0, -0.00046735, 0.0, 2.7327e-05),
    14: (0.0, -0.013583, 0.050722, -0.069709, 0.041709, 0.0, -0.0094091, 0.0, 0.0020649, 0.0, -0.0002394, 0.0, 8.7788e-06),
    15: (0.0, 0.0, 0.0018367, 0.0, 3.5552e-05, 0.0, -1.3027e-05, 0.0, 1.2547e-06, 0.0, -3.6204e-08, 0.0, 0.0),
    16: (0.0, 0.0, 0.0037182, 0.0, 0.00014023, 0.0, -4.815e-05, 0.0, 4.0143e-06, 0.0, -1.1101e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.3, 1.91082),  # 1
        (8.527, 0.696, None),
        (INF, 5.049, 2.00069),
        (INF, 0.445, None),
        (-5.937, 0.3, 1.618),  # 5
        (-91.293, 0.83, 1.94594),
        (-13.577, d7, None),
        (INF, 0.0, None),
        (5.905, 2.025, 1.8208),
        (-6.899, 0.7, 1.69895),  # 10
        (3.959, 1.784, 1.59201),
        (-8.647, d12, None),
        (-21.083, 0.3, 1.5447),
        (5.16, d14, None),
        (14.548, 2.3, 1.5447),  # 15
        (-7.938, 1.608, None),
        (INF, 0.21, 1.5168),
        (INF, 0.64, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9557536B2/table-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
