"""Zoom projection lens, 14 elements, 1 to 1.2 mm, f/1.55 to 1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d16, d23, d27
    1: (0.389, 0.481, 0.03, 0.03, -0.000335),
    2: (0.235, 0.341, 0.231, 0.123, 8.3e-05),
}


def rows(d6, d11, d16, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (3.079, 0.197, 1.804),  # 1
        (18.7, 0.006, None),
        (1.634, 0.072, 1.62041),
        (0.789, 0.397, None),
        (-2.15, 0.062, 1.70154),  # 5
        (1.652, d6, None),
        (6.983, 0.172, 1.83481),
        (-2.12, 0.006, None),
        (1.261, 0.181, 1.834),
        (30.473, 0.054, 1.48749),  # 10
        (0.971, d11, None),
        (-1.692, 0.05, 1.51742),
        (-4.184, 0.006, None),
        (1.72, 0.226, 1.6935),
        (-1.078, 0.055, 1.80518),  # 15
        (-1.726, d16, None),
        (1.426, 0.054, 1.7552),
        (0.923, 0.25, None),
        (-0.788, 0.052, 1.84666),
        (1.997, 0.362, 1.51633),  # 20
        (-0.985, 0.006, None),
        (-33.469, 0.202, 1.834),
        (-1.993, d23, None),
        (2.419, 0.277, 1.834),
        (-5.081, 0.325, None),  # 25
        (INF, 1.25, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227693B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
