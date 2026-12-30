"""Projection lens, 14 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.7761, 0.6564, 1.7432),  # 1
    (10.8807, 0.2034, None),
    (2.4948, 0.1627, 1.6204),
    (1.5099, 0.3157, None),
    (2.8442, 0.122, 1.7859),  # 5
    (1.3871, 0.5568, None),
    (-3.2376, 0.1017, 1.8467),
    (3.2253, 0.9936, None),
    (-8.7215, 0.3552, 1.5163),
    (-2.0911, 1.8569, None),  # 10
    (3.401, 0.0936, 1.762),
    (2.0452, 0.1627, 1.8052),
    (38.1392, 1.0055, None),
    (2.7193, 0.3999, 1.8052),
    (-1.024, 0.0936, 1.7552),  # 15
    (1.7858, 0.1986, None),
    (-9.3394, 0.3382, 1.4875),
    (-0.8469, 0.0936, 1.8467),
    (-2.0888, 0.6869, None),
    (-9.1991, 0.2848, 1.713),  # 20
    (-1.918, 0.0122, None),
    (3.6012, 0.4882, 1.6485),
    (-1.8634, 0.1017, 1.8467),
    (-9.5915, 0.6775, None),
    (INF, 1.7412, 1.5163),  # 25
    (INF, -6.4e-05, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317269B1/example-3")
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
