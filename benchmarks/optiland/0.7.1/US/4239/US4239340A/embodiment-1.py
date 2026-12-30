"""Converter lens, 7 elements, -100 mm. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (44.276, 1.935, 1.7425),  # 1
    (22.373, 3.72, None),
    (41.917, 8.483, 1.5927),
    (-45.306, 1.488, None),
    (-42.97, 1.935, 1.7725),  # 5
    (29.737, 11.162, 1.5407),
    (-42.09, 1.488, None),
    (-52.109, 1.935, 1.744),
    (393.49, 5.305, None),
    (563.01, 13.692, 1.4875),  # 10
    (-27.467, 0.223, None),
    (-108.51, 2.232, 1.805),
    (144.116, -139.888998, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4239340A/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
