"""Projection lens, 10 elements, 70 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (79.787, 2.4, 1.761818),  # 1
    (54.557, 17.723, None),
    (59.224, 14.33, 1.846663),
    (371.522, 0.1, None),
    (44.512, 8.415, 1.846663),  # 5
    (23.994, 13.423, None),
    (36756.0, 20.0, 1.487489),
    (36.944, 17.695, None),
    (144.342, 11.192, 1.804199),
    (-42.186, 0.1, None),  # 10
    (-58.948, 3.549, 1.58143),
    (528.605, 2.792, None),
    (INF, 13.098, None),
    (-55.313, 8.041, 1.846663),
    (88.711, 10.637, 1.658435),  # 15
    (-54.793, 0.1, None),
    (453.429, 6.406, 1.804199),
    (-104.659, 85.154, None),
    (90.991, 7.776, 1.804199),
    (445.776, 41.494137, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226129B1/embodiment-1")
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
