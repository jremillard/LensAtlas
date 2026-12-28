"""US5774272A/embodiment-1: microscope objective, 9 elements, 100 mm, NA 0.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius, thickness, index
    (23.164, 4.8, 1.49782),  # 1
    (-68.121, 1.3, 1.6968),
    (248.185, 0.1, None),
    (22.894, 3.2, 1.49782),
    (45.031, 0.1, None),  # 5
    (15.356, 4.2, 1.49782),
    (187.326, 2.5, 1.69911),
    (-46.357, 4.3, 1.67163),
    (8.87, 13.0, None),
    (-8.236, 1.3, 1.74443),  # 10
    (21.8, 3.5, 1.59951),
    (-18.208, 14.0, None),
    (225.481, 3.2, 1.67025),
    (-21.504, 9.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5774272A/embodiment-1")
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
