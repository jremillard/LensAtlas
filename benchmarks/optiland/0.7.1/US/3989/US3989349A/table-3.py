"""Camera lens, 6 elements, 1.48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.074  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.18, 0.21, 1.717),  # 1
    (-3.655, 0.01, None),
    (0.955, 0.42, 1.657),
    (-1.513, 0.17, 1.805),
    (2.066, 0.08, None),  # 5
    (-2.166, 0.76, 1.847),
    (1.064, 0.15, None),
    (5.136, 0.23, 1.713),
    (-1.036, 0.01, None),
    (0.922, 0.23, 1.658),  # 10
    (-12.883, 0.2863799, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3989349A/table-3")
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
