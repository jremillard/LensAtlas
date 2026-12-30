"""Camera lens, 7 elements, 16 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (22.067, 3.09, 1.71299),  # 1
    (608.813, 0.3, None),
    (11.324, 2.9, 1.48749),
    (6.283, 3.49, None),
    (INF, 1.87, None),  # 5
    (INF, 2.13, None),
    (-7.012, 2.99, 1.72825),
    (39.275, 3.82, 1.71299),
    (-11.486, 0.3, None),
    (69.755, 2.43, 1.8061),  # 10
    (-22.568, 0.3, None),
    (21.372, 3.44, 1.84666),
    (11.212, 1.3, None),
    (13.24, 3.29, 1.71299),
    (-239.367, 9.73, None),  # 15
    (INF, 0.75, 1.51633),
    (INF, 0.49846, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9170398B2/example-2")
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
