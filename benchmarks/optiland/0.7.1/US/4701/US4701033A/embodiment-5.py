"""Zoom lens, 10 elements, 39 to 62 mm, f/3.5 to 4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d8, d16, d18
    1: (2.0, 5.032, 12.99, 10.009319),
    2: (13.497, 2.139, 3.028, 22.86291),
}


def rows(d5, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (72.478, 1.5, 1.84666),  # 1
        (33.038, 3.3, 1.6968),
        (105.233, 0.15, None),
        (20.139, 3.7, 1.6968),
        (42.916, d5, None),  # 5
        (-39.345, 1.1, 1.7425),
        (21.444, 1.7, 1.84666),
        (43.595, d8, None),
        (47.768, 1.777, 1.7725),
        (-48.305, 0.15, None),  # 10
        (20.195, 1.75, 1.72),
        (132.66, 0.28, None),
        (-75.7, 1.222, 1.80518),
        (23.071, 2.913, None),
        (54.355, 2.785, 1.66446),  # 15
        (-32.663, d16, None),
        (-17.493, 1.8, 1.7725),
        (-62.281, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4701033A/embodiment-5")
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
