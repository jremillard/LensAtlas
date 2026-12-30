"""Projection zoom lens, 15 elements, 1 to 1.36 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d8, d11, d15, d26, d30
    1: (0.668, 2.154, 0.514, 0.391, 0.014, -0.00202087),
    2: (0.443, 1.653, 0.871, 0.286, 0.485, -0.002036546),
    3: (0.351, 1.4857, 1.1049, 0.104, 0.6919, -0.002097769),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    3: (2.80853, -0.00841, 0.02524, 0.11841, -0.24839, 0.09359, 0.09152, -0.05901, -0.04528, 0.04847, -0.01238),
    4: (-1.14697, -0.00061, 0.05109, 0.19728, -0.34373, 0.1119, 0.08015, 0.0125, -0.05993, -0.03007, 0.03281),
}  # fmt: skip


def rows(d6, d8, d11, d15, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (2.823, 0.225, 1.801),  # 1
        (1.486, 0.375, None),
        (2.849, 0.261, 1.491),
        (1.187, 0.816, None),
        (-2.65, 0.095, 1.497),  # 5
        (2.938, d6, None),
        (7.213, 0.463, 1.804),
        (-3.313, d8, None),
        (3.403, 0.434, 1.5814),
        (-1.708, 0.082, 1.8467),  # 10
        (-2.594, d11, None),
        (-2.028, 0.073, 1.7618),
        (-2.895, 0.213, None),
        (136.147, 0.072, 1.6204),
        (2.708, d15, None),  # 15
        (1.599, 0.347, 1.6727),
        (-2.479, 0.032, None),
        (-3.319, 0.069, 1.8),
        (1.704, 0.089, None),
        (3.922, 0.264, 1.4875),  # 20
        (-2.103, 0.101, None),
        (-1.195, 0.075, 1.8061),
        (2.305, 0.476, 1.497),
        (-1.836, 0.01, None),
        (6.883, 0.467, 1.497),  # 25
        (-2.038, d26, None),
        (4.949, 0.281, 1.8061),
        (-9.796, 0.961, None),
        (INF, 1.488, 1.5163),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9164264B2/example-4")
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
