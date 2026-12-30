"""Endoscope objective, 4 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.04381, 1.883),  # 1
    (0.8436, 0.2409, None),
    (INF, 0.4275, None),
    (1.9713, 0.6727, 1.84666),
    (0.9857, 1.3142, 1.51633),  # 5
    (-1.3015, 0.7051, None),
    (INF, 0.1095, None),
    (2.2431, 0.8785, 1.788),
    (INF, 0.0329, None),
    (INF, 1.3142, 1.514),  # 10
    (INF, 0.0329, None),
    (INF, 0.4381, 1.883),
    (INF, 0.219, None),
    (INF, 0.8761, 1.883),
    (INF, 0.3286, 1.497),  # 15
    (INF, 0.0329, None),
    (INF, 0.0008550645, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6855110B2/lens-table-1")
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
