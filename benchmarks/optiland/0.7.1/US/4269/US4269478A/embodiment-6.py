"""Laser scanning lens, 5 elements, 1 mm, f/29.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5145  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (-0.2104, 0.02, 1.64488),  # 1
    (-0.1608, 0.0184, None),
    (-0.1498, 0.0195, 1.57343),
    (7.7024, 0.0154, None),
    (-4.4646, 0.0274, 1.62791),  # 5
    (-0.5157, 0.0022, None),
    (-1.1407, 0.0362, 1.62791),
    (-0.356, 0.0022, None),
    (-0.8187, 0.035, 1.62791),
    (-0.3713, 1.2153, None),  # 10
    (INF, 0.0135, 1.52002),
    (INF, 0.000224, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4269478A/embodiment-6")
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
