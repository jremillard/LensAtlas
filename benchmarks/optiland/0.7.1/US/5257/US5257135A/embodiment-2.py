"""Zoom lens, 6 elements, 36 to 102 mm, f/4.6 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (0.95, 19.654, 47.37593),
    2: (13.217, 10.438, 56.59116),
    3: (24.172, 1.5, 65.53355),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 6.4627e-06, 8.1225e-09, -3.0097e-11, 0.0, 0.0),
    3: (0.0, -1.2816e-06, 3.6498e-09, -4.2964e-11, 0.0, 0.0),
    4: (0.0, -4.6096e-06, 9.1871e-09, -1.2292e-11, 0.0, 0.0),
    5: (0.0, 1.7482e-05, -3.0678e-07, 2.073e-09, -1.01e-11, 2.52e-14),
    7: (0.0, -7.022e-05, 2.6665e-07, -1.3127e-10, -2.34e-11, 4.95e-14),
    8: (0.0, -8.4297e-05, 1.8892e-07, -2.1607e-09, -3.0123e-12, -3.5247e-15),
    10: (0.0, -1.8252e-05, 2.5899e-08, -1.8e-09, 1.0313e-11, -1.6795e-14),
    12: (0.0, 2.62e-05, 9.821e-08, 2.7905e-10, 0.0, 0.0),
    13: (0.0, 8.0376e-05, 2.625e-07, 1.4932e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (123.882, 1.9, 1.762),  # 1
        (28.691, 2.2, None),
        (25.391, 6.3, 1.6583),
        (-97.697, d4, None),
        (-301.618, 1.5, 1.7545),  # 5
        (13.366, 4.7, None),
        (56.455, 4.0, 1.7552),
        (639.492, d8, None),
        (INF, 2.0, None),
        (17.15, 6.5, 1.618),  # 10
        (-42.545, 5.45, None),
        (-46.238, 4.7, 1.84666),
        (101.481, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-2")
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
