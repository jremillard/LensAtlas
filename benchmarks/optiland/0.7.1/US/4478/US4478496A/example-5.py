"""Tele zoom with fixed rear part, 103 to 195.3 mm, F/4.5, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d21
    1: (1.47, 14.87, 53.729495),
    2: (32.53, 7.81, 53.746178),
    3: (46.23, 1.91, 53.742166),
}


def rows(d4, d9, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (87.91, 2.2, 1.80518),  # 1
        (54.23, 1.3, None),
        (56.62, 7.5, 1.60738),
        (-305.76, d4, None),
        (-1042.38, 1.6, 1.54771),  # 5
        (56.52, 3.63, None),
        (-52.77, 1.6, 1.67),
        (36.2, 3.7, 1.84666),
        (105.44, d9, None),
        (170.73, 5.0, 1.713),  # 10
        (-59.07, 0.77, None),
        (-85.88, 1.9, 1.7552),
        (-137.92, 0.15, None),
        (56.1, 6.7, 1.58267),
        (-45.28, 1.8, 1.84666),  # 15
        (-329.48, 12.2, None),
        (INF, 44.39, None),
        (148.25, 3.8, 1.61117),
        (-102.26, 14.64, None),
        (-39.12, 2.5, 1.60729),  # 20
        (-160.99, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4478496A/example-5")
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
