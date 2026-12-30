"""Endoscope objective, 9 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.6278, 1.883),  # 1
    (2.0066, 0.6489, None),
    (INF, 0.0471, None),
    (INF, 0.9417, 1.518),
    (INF, 0.1473, None),  # 5
    (-36.9819, 0.7582, 1.883),
    (2.493, 0.4976, None),
    (-7.9998, 0.609, 1.92286),
    (-3.2815, 0.5733, None),
    (-5.6123, 0.624, 1.51633),  # 10
    (-6.9299, 1.4464, None),
    (INF, 0.0471, None),
    (-15.5514, 0.8969, 1.84666),
    (-1.3261, 0.3924, 2.0033),
    (-4.7763, 0.0314, None),  # 15
    (INF, 0.0471, None),
    (22.597, 0.8137, 1.48749),
    (-2.3801, 0.0471, None),
    (15.69, 0.9006, 1.58913),
    (-2.0398, 0.4708, 1.92286),  # 20
    (-5.9644, 0.4377, None),
    (INF, 0.0471, None),
    (INF, 5.1529, 1.72916),
    (INF, 1.2712, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9182585B2/lens-table-6")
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
