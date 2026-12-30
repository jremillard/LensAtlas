"""Zoom lens, 10 elements, 36 to 68.5 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16, d18
    1: (46.17, 4.97, 39.001439),
    2: (20.52, 12.71, 39.00804),
    3: (2.71, 22.95, 38.999419),
}


def rows(d6, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (93.778, 1.98, 1.834),  # 1
        (29.536, 5.08, None),
        (110.085, 1.88, 1.834),
        (38.475, 3.14, None),
        (36.39, 5.96, 1.80518),  # 5
        (146.041, d6, None),
        (83.524, 4.07, 1.7432),
        (-36.472, 1.38, 1.84666),
        (-65.555, 0.1, None),
        (27.042, 3.33, 1.7725),  # 10
        (65.989, 3.89, None),
        (-89.535, 8.05, 1.60311),
        (-545.583, 1.1, 1.7552),
        (23.282, 4.5, None),
        (301.296, 4.43, 1.58267),  # 15
        (-27.87, d16, None),
        (-225.392, 1.6, 1.53172),
        (481.879, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726667A/example-8")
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
