"""Projection lens, 13 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.9684, 0.6099, 1.7454),  # 1
    (11.533, 0.2036, None),
    (2.4567, 0.1629, 1.6437),
    (1.5029, 0.3155, None),
    (2.8438, 0.1221, 1.7859),  # 5
    (1.463, 0.541, None),
    (-3.2741, 0.1018, 1.8467),
    (2.7837, 1.1966, None),
    (480.444, 0.3515, 1.5163),
    (-2.1739, 1.5415, None),  # 10
    (3.6902, 0.0936, 1.8044),
    (1.8652, 0.2997, 1.8052),
    (117.3455, 0.6992, None),
    (INF, 0.8274, None),
    (2.9072, 0.2036, 1.8467),  # 15
    (1.8875, 0.1723, None),
    (-12.7493, 0.3738, 1.5182),
    (-0.9304, 0.0936, 1.8201),
    (-2.6965, 0.4662, None),
    (-26.4203, 0.3255, 1.7859),  # 20
    (-1.9952, 0.0122, None),
    (3.344, 0.4762, 1.6854),
    (-2.2395, 0.1018, 1.8467),
    (-47.8082, 0.6519, None),
    (INF, 1.7426, 1.5163),  # 25
    (INF, -0.000114, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317269B1/example-2")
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
