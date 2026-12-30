"""Zoom lens, 5 elements, 39.199 to 73.619 mm, f/4.66 to 8.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (10.5, 10.180142),
    2: (4.67, 27.864849),
    3: (1.75, 44.495254),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (15.254, 6.05242e-05, -4.37391e-07, 3.29439e-08, -3.79858e-10),
    7: (41.974, 9.80863e-05, 2.43358e-07, 1.56958e-08, -6.23347e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (30.546, 1.6, 1.49241),  # 1
        (32.022, 1.37, None),
        (293.857, 1.09, 1.58144),
        (9.742, 12.14, 1.51823),
        (-12.946, 0.61, None),  # 5
        (INF, d6, None),
        (-53.632, 2.4, 1.49241),
        (-47.031, 6.97, None),
        (-10.0, 1.91, 1.52542),
        (-39.042, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195210B1/embodiment-2")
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
