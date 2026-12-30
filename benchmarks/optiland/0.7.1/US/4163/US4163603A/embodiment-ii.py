"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (375.51, 17.14, 1.67025),  # 1
    (1909.351, 0.82, None),
    (189.796, 16.33, 1.77279),
    (61.633, 13.67, None),
    (125.367, 5.31, 1.6968),  # 5
    (62.449, 15.1, None),
    (246.939, 28.57, 1.66755),
    (-2564.49, 0.41, None),
    (157.673, 4.49, 1.6968),
    (93.878, 8.69, None),  # 10
    (124.898, 32.24, 1.7495),
    (-934.694, 10.82, None),
    (-1846.653, 16.33, 1.56384),
    (-93.016, 19.18, None),
    (-115.51, 9.8, 1.74443),  # 15
    (-93.878, 3.27, 1.80518),
    (226.122, 5.71, None),
    (-696.873, 13.88, 1.74443),
    (-92.653, 0.41, None),
    (612.245, 15.1, 1.6968),  # 20
    (-191.984, 157.811977, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4163603A/embodiment-ii")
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
