"""Camera lens, 6 elements, 1.17 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.059  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.794, 0.21, 1.717),  # 1
    (-3.655, 0.01, None),
    (0.955, 0.42, 1.657),
    (-1.513, 0.04, 1.805),
    (3.8, 0.08, None),  # 5
    (-2.166, 0.19, 1.847),
    (1.03, 0.15, None),
    (5.136, 0.23, 1.713),
    (-1.036, 0.01, None),
    (1.153, 0.23, 1.641),  # 10
    (42.916, 0.3667212, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3989349A/table-2")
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
