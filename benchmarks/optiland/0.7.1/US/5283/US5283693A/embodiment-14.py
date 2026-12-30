"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (19.988, 47.882272),
    2: (11.022, 59.010316),
    3: (4.5, 74.299237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.8761e-05, -1.5305e-07, 4.5908e-09, -3.4295e-11, 2.1624e-13),
    3: (0.0, -0.00017569, -5.9719e-07, -7.9896e-09, -9.6881e-11, -5.3336e-13),
    4: (0.0, -0.0001291, -1.3775e-07, -5.8539e-09, 1.0359e-11, 1.0473e-13),
    5: (0.0, -1.5664e-05, 1.0003e-07, -3.3605e-09, 2.9786e-11, -8.3124e-14),
    7: (0.0, 4.4362e-05, -1.3619e-07, 6.9744e-10, 3.6316e-12, -2.5001e-13),
    8: (0.0, 0.00011504, 2.4271e-07, 2.5414e-09, -8.1397e-14, -1.0403e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (333.414, 1.5, 1.7545),  # 1
        (17.948, 4.796, None),
        (-231.693, 4.244, 1.75),
        (-56.618, d4, None),
        (15.212, 5.1, 1.5817),  # 5
        (-195.704, 4.554, None),
        (676.004, 4.843, 1.8335),
        (49.752, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-14")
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
