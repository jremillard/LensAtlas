"""Reproduction lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (32.05, 5.76, 1.7762),  # 1
    (111.86, 0.9, None),
    (43.84, 5.54, 1.4985),
    (INF, 0.0, None),
    (INF, 1.49, 1.658),  # 5
    (24.79, 11.87, None),
    (INF, 11.9, None),
    (-15.49, 1.46, 1.658),
    (-45.08, 0.0, None),
    (-45.08, 5.87, 1.4985),  # 10
    (-20.98, 0.69, None),
    (-92.72, 4.93, 1.7762),
    (-34.92, 144.438, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366412B1/embodiment-4")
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
