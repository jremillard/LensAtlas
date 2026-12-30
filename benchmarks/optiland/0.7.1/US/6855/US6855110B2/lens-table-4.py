"""Endoscope objective, 2 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.0372, 1.883),  # 1
    (INF, 0.0926, None),
    (-0.6631, 0.9568, 1.883),
    (-0.8176, 0.0926, None),
    (1.6107, 0.926, 1.514),  # 5
    (INF, 0.3704, 1.883),
    (INF, 0.1852, None),
    (INF, 0.7408, 1.883),
    (INF, 0.463, 1.497),
    (INF, 0.0278, None),  # 10
    (INF, 0.0037, None),
    (INF, 0.0001158798, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6855110B2/lens-table-4")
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
