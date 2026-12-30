"""Copying lens, 8 elements, 100 mm, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.372, 4.971, 1.741),  # 1
    (26.532, 0.123, None),
    (17.54, 2.001, 1.69895),
    (13.967, 5.05, None),
    (90.826, 2.079, 1.4645),  # 5
    (-111.706, 2.714, 1.6393),
    (360.541, 3.076, None),
    (INF, 3.076, None),
    (-360.541, 2.714, 1.6393),
    (111.706, 2.079, 1.4645),  # 10
    (-90.826, 5.05, None),
    (-13.967, 2.001, 1.69895),
    (-17.54, 0.123, None),
    (-26.532, 4.971, 1.741),
    (-20.372, 179.211001, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4738517A/example-3")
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
