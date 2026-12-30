"""Ultraviolet warning lens with filter crystals, 120 degrees, f/0.69. Optiland 0.7.1.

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
    (86.13902, 4.1148, 1.4584),  # 1
    (22.9743, 23.495, None),
    (106.47934, 20.71878, 1.4584),
    (-42.01668, 1.778, None),
    (66.9544, 25.019, 1.51),  # 5
    (-66.9544, 0.508, None),
    (31.8516, 15.79372, 1.4584),
    (INF, 0.254, 1.3),
    (INF, 0.1016, 1.48),
    (INF, 8.13308, 1.54),  # 10
    (INF, 0.3302, 1.3),
    (INF, 5.588, 1.4584),
    (INF, 5.718381, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5504618A/table-3")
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
