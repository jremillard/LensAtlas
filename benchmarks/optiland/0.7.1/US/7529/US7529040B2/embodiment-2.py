"""Projection lens, 9 elements, 69 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (489.067, 7.5, 1.744),  # 1
    (76.083, 17.565, None),
    (-65.74, 7.5, 1.7552),
    (166.123, 4.232, None),
    (-1167.668, 24.0, 1.7552),  # 5
    (-95.446, 0.992, None),
    (191.825, 23.0, 1.6584),
    (-101.162, 132.991, None),
    (INF, 19.359, None),
    (-79.551, 24.881, 1.6727),  # 10
    (92.129, 7.145, None),
    (107.711, 13.349, 1.6584),
    (-108.508, 25.694, None),
    (448.856, 6.0, 1.6204),
    (56.51, 17.0, 1.497),  # 15
    (-133.601, 0.2, None),
    (107.738, 9.199, 1.497),
    (-409.37, 17.0, None),
    (INF, 116.5, 1.5168),
    (INF, 3.0, 1.5085),  # 20
    (INF, 0.3237614, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529040B2/embodiment-2")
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
