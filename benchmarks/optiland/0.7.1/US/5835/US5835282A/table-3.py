"""Zoom lens, 17 elements, 76.5 to 147 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13, d22, d25, d28
    1: (6.86, 39.87, 15.83, 14.08, 43.35213),
    2: (21.6, 26.72, 14.88, 15.03, 41.64896),
    3: (30.71, 2.5, 4.5, 25.42, 56.73562),
}


def rows(d7, d13, d22, d25, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (104.37, 6.47, 1.74809),  # 1
        (491.66, 0.1, None),
        (101.64, 8.06, 1.49782),
        (-1199.3, 4.7, None),
        (-1569.8, 1.5, 1.79504),  # 5
        (115.3, 5.26, 1.49782),
        (2311.9, d7, None),
        (358.3, 3.73, 1.86074),
        (-131.92, 1.5, 1.79668),
        (79.29, 5.77, None),  # 10
        (-73.33, 1.5, 1.8041),
        (54.22, 4.03, 1.80518),
        (220.91, d13, None),
        (INF, 2.0, None),
        (-278.03, 1.5, 1.80518),  # 15
        (113.69, 6.53, 1.74809),
        (-73.83, 0.1, None),
        (132.15, 3.49, 1.796681),
        (-470.58, 0.1, None),
        (50.32, 6.88, 1.74809),  # 20
        (-304.05, 1.6, 1.80518),
        (98.07, d22, None),
        (-156.37, 3.43, 1.80518),
        (-55.2, 3.78, 1.64),
        (43.0, d25, None),  # 25
        (166.07, 5.54, 1.8041),
        (-38.32, 1.5, 1.80518),
        (-90.59, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835282A/table-3")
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
