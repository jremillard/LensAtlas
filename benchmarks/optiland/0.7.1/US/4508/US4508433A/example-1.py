"""Macro telephoto lens, 9 elements, 68.595 to 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15
    1: (5.2012, 23.9514, 57.92752),
    2: (43.7838, 4.7219, 57.92753),
}


def rows(d7, d12, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (48.068, 3.29, 1.48749),  # 1
        (-746.918, 0.101, None),
        (37.358, 2.024, 1.69895),
        (22.056, 5.062, 1.48749),
        (159.043, 3.821, None),  # 5
        (18.191, 2.024, 1.72342),
        (16.497, d7, None),
        (-72.392, 1.265, 1.48749),
        (51.498, 1.648, None),
        (-137.953, 2.024, 1.834),  # 10
        (-35.673, 1.012, 1.48749),
        (48.844, d12, None),
        (127.841, 1.265, 1.80518),
        (53.848, 2.024, 1.6968),
        (-73.034, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4508433A/example-1")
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
