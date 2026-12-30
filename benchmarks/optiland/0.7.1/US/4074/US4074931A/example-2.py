"""Zoom lens, 7 elements, 36 to 68.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (47.085, 44.608291),
    2: (0.784, 65.581241),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (71.093, 1.98, 1.757),  # 1
        (28.42, 9.85, None),
        (-119.378, 1.4, 1.6935),
        (79.402, 3.21, None),
        (54.563, 4.99, 1.77551),  # 5
        (-1111.494, d6, None),
        (52.129, 5.0, 1.726),
        (-187.526, 2.0, None),
        (35.85, 6.41, 1.795),
        (83.058, 2.59, None),  # 10
        (-122.606, 13.33, 1.80518),
        (26.523, 3.78, None),
        (101.957, 3.8, 1.757),
        (-47.12, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4074931A/example-2")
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
