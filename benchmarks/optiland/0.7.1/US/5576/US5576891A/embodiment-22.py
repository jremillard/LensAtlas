"""Zoom lens, 7 elements, 39.157 to 101.993 mm, f/4.6 to 9.1. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (16.12, 7.019978),
    2: (7.71, 31.101333),
    3: (2.5, 69.95994),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.7489, 1.00234e-05, 1.08585e-08, 1.88892e-09, 7.66249e-11),
    11: (0.46689, -8.07997e-06, -2.81752e-08, -3.12182e-10, -9.78419e-13),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.492, 2.12, 1.56732),  # 1
        (41.791, 1.53, None),
        (-15.702, 1.5, 1.835),
        (17.199, 0.1, None),
        (15.851, 4.57, 1.58913),  # 5
        (-16.093, 0.73, None),
        (67.454, 3.69, 1.58313),
        (-23.919, 0.5, None),
        (INF, d9, None),
        (-66.431, 3.02, 1.70154),  # 10
        (-21.513, 3.04, None),
        (-14.6, 1.5, 1.7433),
        (-412.592, 2.74, None),
        (-22.662, 1.8, 1.48749),
        (-43.322, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-22")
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
