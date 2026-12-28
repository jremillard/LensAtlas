"""US4059342A/example-1: microscope objective, 7 elements, 1 mm, NA 0.95. Optiland 0.7.1.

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
    (-8.8456, 0.7584, 1.48656),  # 1
    (-1.2289, 0.1724, 1.64),
    (-6.1689, 0.0689, None),
    (4.445, 0.5171, 1.618),
    (-73.2347, 0.1724, None),  # 5
    (1.3354, 1.0686, 1.43389),
    (-1.7615, 0.1724, 1.74),
    (49.3888, 0.1551, None),
    (1.1717, 0.4137, 1.43389),
    (8.7677, 0.0172, None),  # 10
    (0.5966, 0.586, 1.7725),
    (0.7729, 0.11417, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4059342A/example-1")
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
