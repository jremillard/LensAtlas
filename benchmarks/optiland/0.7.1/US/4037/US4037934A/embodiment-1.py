"""US4037934A/embodiment-1: microscope objective, 7 elements, 1 mm, NA 0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.9

ROWS = [  # radius, thickness, index
    (-7.543, 0.764, 1.487),  # 1
    (-1.212, 0.174, 1.618),
    (-5.787, 0.069, None),
    (8.101, 0.933, 1.618),
    (-16.383, 0.78, None),  # 5
    (1.396, 1.077, 1.4339),
    (-1.755, 0.139, 1.74),
    (-21.33, 0.156, None),
    (1.164, 0.417, 1.4339),
    (5.722, 0.017, None),  # 10
    (0.591, 0.59, 1.774),
    (0.704, 0.107, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4037934A/embodiment-1")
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
