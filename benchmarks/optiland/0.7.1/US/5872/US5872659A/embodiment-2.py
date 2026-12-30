"""Zoom lens, 14 elements, 22.5 to 215 mm, f/4.6 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d27
    1: (1.909, 20.469, 4.635, 4.821, 20.995363),
    2: (22.988, 9.308, 0.437, 4.277, 44.17758),
    3: (40.004, 0.7, 0.3, 2.437, 69.219311),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.9518e-06, 6.1148e-08, -9.4297e-10, 5.6977e-12, -1.1047e-14),
    19: (0.0, -3.0247e-05, 2.2246e-07, 2.2992e-10, -1.4383e-11, -4.6278e-13),
    20: (0.0, 5.5261e-05, 4.348e-07, 1.078e-09, 4.0777e-11, 1.7109e-12),
    24: (0.0, -5.2233e-05, -6.0716e-07, -5.5163e-09, 4.4153e-11, -7.2659e-14),
    25: (0.0, -3.025e-05, -5.4183e-07, -4.2016e-10, -4.4615e-11, 3.72e-13),
}  # fmt: skip


def rows(d5, d13, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (73.195, 0.963, 1.8335),  # 1
        (56.074, 9.333, 1.4931),
        (-672.875, 0.1, None),
        (46.724, 4.952, 1.4931),
        (119.226, d5, None),  # 5
        (53.326, 0.8, 1.7725),
        (13.825, 5.62, None),
        (-39.384, 0.8, 1.7725),
        (143.656, 0.1, None),
        (22.73, 2.585, 1.8335),  # 10
        (537.042, 1.624, None),
        (-24.193, 0.8, 1.7545),
        (177.826, d13, None),
        (INF, 0.8, None),
        (12.696, 4.437, 1.48749),  # 15
        (-37.895, 0.1, None),
        (15.832, 3.241, 1.48749),
        (42.152, 1.51, None),
        (-22.724, 4.075, 1.834),
        (53.768, d20, None),  # 20
        (25.99, 3.287, 1.48749),
        (-18.367, 4.942, 1.8335),
        (-26.858, d23, None),
        (-30.4, 1.522, 1.84666),
        (-20.74, 0.689, None),  # 25
        (-14.377, 0.8, 1.7545),
        (-32.16, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5872659A/embodiment-2")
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
