"""Telephoto lens, 8 elements, 291.01 mm, f/4.1. Optiland 0.7.1.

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
    1: (8.0, 56.67, 80.862368),
    2: (9.06, 55.61, 80.862564),
    3: (22.49, 42.18, 80.864489),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (171.912, 8.09, 1.48749),  # 1
        (-1504.536, 0.5, None),
        (73.414, 12.0, 1.43875),
        (1674.109, 2.73, None),
        (5346.467, 3.5, 1.8044),  # 5
        (240.885, 39.64, None),
        (59.222, 2.5, 1.74999),
        (32.298, 9.31, 1.497),
        (434.058, d9, None),
        (-905.46, 5.71, 1.80518),  # 10
        (-104.036, 2.2, 1.57517),
        (40.921, d12, None),
        (-52.885, 3.5, 1.76867),
        (-47.477, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715116B2/embodiment-5")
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
