"""Zoom lens, 4 elements, 39.2 to 68 mm, f/7.93 to 13.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8
    1: (10.98, 26.53, 8.10171),
    2: (10.52, 14.87, 29.212812),
    3: (9.98, 10.52, 43.017027),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.26e-05, -2.65e-07, 4.89e-09, -5.5e-11),
}  # fmt: skip


def rows(d2, d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (40.65, 1.2, 1.58376),  # 1
        (17.74, d2, None),
        (49.25, 3.0, 1.48749),
        (-16.73, d4, None),
        (-649.37, 3.5, 1.56384),  # 5
        (-27.38, 3.91, None),
        (-19.55, 2.0, 1.70154),
        (74.79, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305148A/example-3")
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
