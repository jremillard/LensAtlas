"""Microscope objective for the lowest powers, 0.5x, NA 0.025, with an auxiliary lens behind the revolver. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (47.761, 8.5, 1.787971),  # 1
    (478.836, 0.2, None),
    (40.27, 7.5, 1.648311),
    (200.049, 4.0, 1.748099),
    (41.174, 19.2, None),  # 5
    (-87.496, 2.0, 1.748099),
    (14.4, 4.0, 1.804581),
    (19.597, 122.8, None),
    (-244.67, 3.5, 1.65844),
    (-31.533, 2.0, 1.75692),  # 10
    (-59.519, 511620.6, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366398B1/table-5")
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
