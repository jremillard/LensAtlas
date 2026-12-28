"""US5739957A/embodiment-1: microscope objective, 11 elements, 1.8 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.04

ROWS = [  # radius, thickness, index
    (-7.7597, 1.98, 1.50378),  # 1
    (6.3963, 3.55, 1.58144),
    (-14.433, 17.79, None),
    (-62.495, 1.19, 1.6779),
    (5.017, 4.8, 1.43389),  # 5
    (-4.993, 1.31, 1.58144),
    (-9.6, 0.3, None),
    (6.824, 4.94, 1.43389),
    (-6.124, 1.19, 1.53172),
    (4.675, 3.67, 1.43389),  # 10
    (-12.019, 0.19, None),
    (3.964, 2.6, 1.497),
    (30.686, 0.15, None),
    (1.564, 1.55, 1.7865),
    (1.086, 0.41, 1.51633),  # 15
    (INF, 0.14, 1.515),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739957A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
