"""Camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.9079, 0.1509, 1.6935),  # 1
    (6.6761, 0.007, None),
    (1.2535, 0.0526, 1.53172),
    (0.4221, 0.1601, None),
    (0.8363, 0.0842, 1.8061),  # 5
    (1.664, 0.094, None),
    (3.5789, 0.0351, 1.58921),
    (0.5181, 0.1686, None),
    (1.5972, 0.3611, 1.80518),
    (-4.6263, 0.0772, None),  # 10
    (36.1202, 0.1719, 1.7725),
    (-0.7118, 0.0558, None),
    (-0.7948, 0.0351, 1.80518),
    (1.7791, 0.0714, None),
    (-1.5582, 0.0807, 1.6968),  # 15
    (-0.8083, 0.0053, None),
    (8.4093, 0.1193, 1.6968),
    (-1.0326, 1.287651, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4188092A/example-4")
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
