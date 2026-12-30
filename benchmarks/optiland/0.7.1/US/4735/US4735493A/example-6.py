"""Zoom lens, 10 elements, 100 to 171.6 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d18
    1: (51.39, 24.311, 136.990101),
    2: (22.542, 11.92, 168.336773),
    3: (3.538, 5.307, 203.630057),
}


def rows(d8, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (266.028, 10.47, 1.6134),  # 1
        (858.511, 0.35, None),
        (214.852, 4.78, 1.7859),
        (58.924, 24.64, None),
        (-494.705, 4.42, 1.7859),  # 5
        (102.987, 6.05, None),
        (94.265, 13.67, 1.80518),
        (730.947, d8, None),
        (187.246, 17.34, 1.6968),
        (-79.649, 4.79, 1.80518),  # 10
        (-226.562, d11, None),
        (64.034, 23.0, 1.72047),
        (-82.539, 3.96, 1.8061),
        (-10637.4, 4.35, None),
        (-164.428, 3.54, 1.72825),  # 15
        (55.987, 2.62, None),
        (377.558, 19.86, 1.52542),
        (-65.259, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735493A/example-6")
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
