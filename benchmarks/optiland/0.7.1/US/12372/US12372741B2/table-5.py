"""Telephoto lens, 20 elements, 489.98 mm, f/5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (301.516, 7.653, 1.5186),  # 1
    (-2994.078, 0.248, None),
    (74.588, 16.015, 1.433837),
    (529.942, 42.196, None),
    (60.571, 11.051, 1.437001),  # 5
    (-204.604, 2.0, 1.816),
    (358.323, 0.509, None),
    (1130.257, 2.0, 1.816),
    (40.518, 10.429, 1.437001),
    (-366.911, 18.665, None),  # 10
    (-92.65, 5.315, 1.66382),
    (-46.744, 1.75, 1.61266),
    (-89.781, 0.1, None),
    (INF, 3.286, None),
    (546.83, 1.5, 1.496997),  # 15
    (50.544, 38.932, None),
    (-43.675, 3.106, 1.48749),
    (-39.919, 17.617, None),
    (196.739, 4.641, 1.60342),
    (-46.252, 1.375, 1.59319),  # 20
    (44.844, 2.75, None),
    (-2713.065, 1.375, 1.59349),
    (63.562, 2.5, None),
    (38.733, 6.368, 1.58144),
    (-73.473, 1.75, 1.59319),  # 25
    (-1339.601, 0.1, None),
    (112.83, 1.75, 1.92286),
    (24.865, 7.42, 1.737999),
    (-148.051, 0.889, None),
    (-62.799, 1.75, 1.816),  # 30
    (29.752, 6.237, 1.737999),
    (306.38, 0.1, None),
    (56.901, 4.936, 1.60342),
    (1041.086, 53.15855, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372741B2/table-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
