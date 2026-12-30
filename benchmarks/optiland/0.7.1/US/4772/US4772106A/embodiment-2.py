"""Zoom lens, 6 elements, 41.2 to 58.2 mm, f/4.6 to 6.6. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (11.678, 12.99792),
    2: (2.353, 34.481627),
}


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (14.909, 4.2, 1.7352),  # 1
        (48.227, 1.66, None),
        (-35.192, 1.0, 1.80518),
        (15.566, 3.56, None),
        (48.548, 2.4, 1.56732),  # 5
        (-65.407, 0.15, None),
        (47.955, 3.0, 1.5927),
        (-20.866, 2.0, None),
        (INF, d9, None),
        (-620.617, 2.96, 1.53172),  # 10
        (-21.732, 2.44, None),
        (-16.588, 1.1, 1.834),
        (1107.775, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4772106A/embodiment-2")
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
