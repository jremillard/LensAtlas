"""Zoom lens, 7 elements, 5.91 to 17.11 mm, f/2.84 to 4.97. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12, d14
    1: (16.3, 5.222, 2.691, 1.707176),
    2: (6.01, 11.777, 2.691, 1.704335),
    3: (2.452, 18.338, 2.691, 1.699521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.697695, 1.04106e-05, 2.70822e-06, -1.37393e-07, 1.33649e-09),
    6: (-3.016323, -0.000227999, -2.57731e-05, 6.33424e-07, -7.03879e-08),
    12: (-35.579202, -0.000725275, 2.99853e-05, -7.06392e-07, 4.67696e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (250.0, 1.3, 1.751),  # 1
        (5.063, 1.66, None),
        (8.74, 2.09, 1.785),
        (27.755, d4, None),
        (INF, 0.64, None),  # 5
        (8.283, 2.7, 1.515),
        (-14.699, 0.1, None),
        (11.28, 1.95, 1.804),
        (-5.377, 0.6, 1.648),
        (4.457, d10, None),  # 10
        (37.5, 1.74, 1.515),
        (-16.768, d12, None),
        (INF, 2.35, 1.517),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-3")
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
