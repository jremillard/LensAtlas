"""Eyepiece, 4 elements, 82 mm. Optiland 0.7.1.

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

POSITIONS = {  # d4, d6
    1: (1.26, 2.19),
    2: (0.44, 3.01),
    3: (2.95, 0.5),
}

ASPHERES = {  # surface: K, A4
    1: (0.0, 8.446e-06),
    6: (0.0, 6.193e-07),
    8: (0.0, 1.873e-05),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (28.437, 2.45, 1.49176),  # 1
        (109.333, 1.647, None),
        (-34.76, 1.5, 1.58547),
        (32.377, d4, None),
        (30.009, 2.81, 1.58547),  # 5
        (-42.063, d6, None),
        (18.384, 3.374, 1.58547),
        (16.5, 15.23, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6253033B1/embodiment-2")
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
