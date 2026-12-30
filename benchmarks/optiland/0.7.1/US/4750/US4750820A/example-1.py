"""Microfilm reader zoom lens 19.1 to 44.4 mm, 20 to 47 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.96  # no value depends on it

POSITIONS = {  # d6, d14
    1: (24.064, 22.361),
    2: (1.0, 43.654),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (29.315, 1.2, 1.7495),  # 1
        (12.368, 5.34, None),
        (-35.608, 1.2, 1.741),
        (90.415, 0.1, None),
        (26.883, 2.1, 1.84666),  # 5
        (347.656, d6, None),
        (INF, 1.0, None),
        (50.004, 2.55, 1.834),
        (-58.981, 0.1, None),
        (19.467, 7.02, 1.60729),  # 10
        (-26.243, 8.42, 1.80518),
        (14.005, 5.4, None),
        (44.992, 2.2, 1.8042),
        (-45.909, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4750820A/example-1")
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
