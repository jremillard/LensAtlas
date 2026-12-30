"""Laser scanning lens, 7 elements, 151.05 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-65.152, 13.0, 1.70425),  # 1
    (-111.735, 9.165, None),
    (-105.164, 26.743, 1.70425),
    (-96.591, 1.5, None),
    (-356.941, 20.496, 1.70425),  # 5
    (-175.795, 1.5, None),
    (3096.44, 19.698, 1.70425),
    (-416.198, 1.5, None),
    (330.069, 19.072, 1.70425),
    (1718.947, 1.5, None),  # 10
    (185.035, 35.0, 1.70425),
    (251.877, 1.5, None),
    (208.839, 40.0, 1.70425),
    (120.211, 116.110801, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055663A/example-6")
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
