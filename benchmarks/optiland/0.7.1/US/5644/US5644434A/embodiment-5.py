"""Zoom lens, 6 elements, 28.7 to 56 mm, f/3.62 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (18.0, 10.424, 9.926065),
    2: (11.058, 5.585, 21.85841),
    3: (1.708, 3.6, 32.70613),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    7: (0.0, 0.0, 0.00037145, 0.0, 1.6937e-06, 0.0, -1.5777e-08, 0.0, -1.3227e-10, 0.0, 0.0),
    8: (0.0, 0.0, 0.00039854, 0.0, 2.4461e-06, 0.0, 1.9043e-08, 0.0, 1.0309e-10, 0.0, 0.0),
    9: (0.0, 5.5964e-05, 2.7673e-05, -1.9534e-06, -1.2079e-07, -2.3385e-08, 3.4891e-08, -2.6295e-09, -9.9229e-12, -3.7901e-13, 1.041e-12),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-618.001, 1.0, 1.801),  # 1
        (17.744, 1.131, None),
        (18.554, 5.0, 1.8075),
        (59.284, d4, None),
        (9.344, 5.0, 1.48749),  # 5
        (-24.196, 0.627, None),
        (-11.287, 2.8, 1.7552),
        (-19.945, d8, None),
        (-21.636, 3.35, 1.5834),
        (-14.695, 3.8, None),  # 10
        (-9.176, 1.0, 1.51823),
        (-36.766, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644434A/embodiment-5")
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
