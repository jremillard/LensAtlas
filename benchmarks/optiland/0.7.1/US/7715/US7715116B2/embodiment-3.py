"""Telephoto lens, 8 elements, 290.98 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d9, d12, d14
    1: (14.17, 71.16, 53.971437),
    2: (15.22, 70.11, 53.971295),
    3: (28.3, 57.03, 54.000012),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (159.014, 8.09, 1.48749),  # 1
        (-1026.964, 0.5, None),
        (79.162, 10.55, 1.43875),
        (948.739, 9.15, None),
        (INF, 3.5, 1.804),  # 5
        (186.305, 42.15, None),
        (55.547, 2.87, 1.74399),
        (32.594, 9.23, 1.497),
        (1795.98, d9, None),
        (-299.442, 4.13, 1.84666),  # 10
        (-69.493, 2.2, 1.5714),
        (35.265, d12, None),
        (-80.988, 3.5, 1.65),
        (-54.934, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715116B2/embodiment-3")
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
print(json.dumps(out))
