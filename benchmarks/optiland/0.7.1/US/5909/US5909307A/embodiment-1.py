"""Infrared lens, 4 elements, 22.1 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 4.0  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.00794, 2.7265, 3.4289),  # 1
    (18.59025, 20.40119, None),
    (46.40703, 3.93443, 3.4289),
    (102.36733, 4.1196, None),
    (INF, 13.11475, None),  # 5
    (46.49888, 1.63934, 4.0255),
    (26.31279, 1.96721, None),
    (42.99842, 4.09836, 3.4289),
    (-185.53307, 5.65, None),
    (INF, 3.0, 3.4289),  # 10
    (INF, 3.2, None),
    (INF, 15.65748, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5909307A/embodiment-1")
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
