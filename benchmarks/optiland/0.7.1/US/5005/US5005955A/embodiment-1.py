"""Viewfinder, 4 elements, 12 to 28 mm, f/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.6  # no value depends on it

POSITIONS = {  # d4, d8
    1: (16.8145, 26.261242),
    2: (2.4144, 42.260078),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5, 7.952e-05, 7.787e-06, -3.41e-07, 7.291e-09),
    8: (-0.43, -6.904e-05, 4.542e-06, -4.642e-07, 3.693e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (40.348, 1.3, 1.49108),  # 1
        (4.718, 2.7, None),
        (6.928, 2.2, 1.49108),
        (11.23, d4, None),
        (15.194, 3.5, 1.49108),  # 5
        (-21.164, 2.5, None),
        (-5.077, 2.0, 1.49108),
        (-5.026, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005955A/embodiment-1")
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
print(json.dumps(out))
