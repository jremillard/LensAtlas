"""Telecentric retrofocus lens f/4 with room for a thick prism. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-162.58, 6.7, 1.76182),  # 1
    (-84.77, 23.2, None),
    (-42.475, 4.6, 1.713),
    (462.0, 27.9, None),
    (-420.0, 3.5, 1.48749),  # 5
    (71.5, 22.4, 1.51118),
    (1013.0, 5.9, None),
    (-210.5, 11.8, 1.48749),
    (-53.3, 0.2, None),
    (215.9, 12.4, 1.43387),  # 10
    (-111.84, 6.4, None),
    (-76.6, 3.5, 1.7552),
    (-151.61, 0.2, None),
    (122.27, 13.5, 1.43387),
    (-187.27, 8.2, None),  # 15
    (INF, 130.0, 1.51633),
    (INF, 69.67974, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3947094A/table-1")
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
out["bf_without"] = None  # this program cannot calculate it
print(json.dumps(out))
