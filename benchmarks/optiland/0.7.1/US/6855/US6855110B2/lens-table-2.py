"""Endoscope objective, 4 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3804, 1.883),  # 1
    (INF, 0.1902, None),
    (INF, 2.258, 1.883),
    (INF, 0.1303, None),
    (INF, 0.3804, 1.883),  # 5
    (0.8526, 0.2092, None),
    (INF, 0.3215, None),
    (1.712, 0.499, 1.84666),
    (0.856, 1.1413, 1.51633),
    (-1.1315, 0.716, None),  # 10
    (INF, 0.0951, None),
    (2.0201, 0.763, 1.788),
    (INF, 0.0285, None),
    (INF, 1.1413, 1.514),
    (INF, 0.0285, None),  # 15
    (INF, 0.3804, 1.883),
    (INF, 0.1902, None),
    (INF, 0.7609, 1.883),
    (INF, 0.2853, 1.497),
    (INF, 0.0285, None),  # 20
    (INF, 6.6869e-05, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6855110B2/lens-table-2")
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
