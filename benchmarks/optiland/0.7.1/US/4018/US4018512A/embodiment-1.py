"""Camera lens, 8 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.19931, 0.05, 1.51633),  # 1
    (0.53902, 0.502, None),
    (0.94324, 0.193, 1.77252),
    (-1.80218, 0.18, None),
    (-0.62505, 0.1, 1.72),  # 5
    (-0.37736, 0.03, 1.62606),
    (1.10829, 0.06, None),
    (-2.42094, 0.03, 1.69895),
    (1.28205, 0.12, 1.6968),
    (-0.83459, 0.01, None),  # 10
    (-3.53215, 0.08, 1.6968),
    (-1.01977, 0.01, None),
    (-18.1301, 0.08, 1.6968),
    (-2.17492, 1.071853, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4018512A/embodiment-1")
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
