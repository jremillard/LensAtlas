"""Reproduction lens, 7 elements, 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (82.245, 11.66, 1.6935),  # 1
    (363.69, 0.13, None),
    (47.293, 17.35, 1.6935),
    (471.86, 7.17, 1.62588),
    (26.845, 31.7, None),  # 5
    (-29.04, 9.47, 1.69895),
    (395.26, 11.79, 1.6935),
    (-50.5, 0.2, None),
    (-323.18, 6.74, 1.6935),
    (-64.04, 0.17, None),  # 10
    (194.09, 5.71, 1.6935),
    (-198.2, 26.35, None),
    (INF, 38.67, 1.51633),
    (INF, 11.851, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4517589A/table-12")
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
