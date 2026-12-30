"""Zoom lens, 7 elements, 82 to 158 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (5.429, 17.23, 29.269175),
    2: (18.174, 7.079, 51.764929),
    3: (23.493, 1.0, 75.950266),
}


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (36.656, 5.13, 1.708),  # 1
        (-120.408, 0.86, None),
        (-132.51, 1.0, 1.74),
        (75.976, d4, None),
        (-34.22, 1.0, 1.48749),  # 5
        (-73.401, 12.9, None),
        (INF, 5.68, None),
        (159.548, 2.58, 1.77),
        (-24.967, 0.9, None),
        (-21.289, 0.95, 1.84666),  # 10
        (-34.151, d11, None),
        (-29.184, 1.48, 1.7985),
        (-20.039, 0.1, None),
        (-21.828, 0.95, 1.7545),
        (2732.017, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-12")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
