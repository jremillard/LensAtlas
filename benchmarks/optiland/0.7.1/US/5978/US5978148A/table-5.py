"""Collimating lens for a laser diode, f 6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 9  # not given in the patent
EPD = 0.3  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.51455),  # 1
    (INF, 2.65, None),
    (-4.347, 1.8, 1.69065),
    (-3.432, 0.1, None),
    (-60.57, 1.8, 1.69404),  # 5
    (-6.964, 4.38, None),
    (55.474, 1.6, 1.83928),
    (9.605, 2.25, 1.45488),
    (-10.909, 100.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978148A/table-5")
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
