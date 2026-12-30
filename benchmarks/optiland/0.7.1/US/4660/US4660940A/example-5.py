"""Camera lens, 9 elements, 100 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (686.459, 9.352, 1.51633),  # 1
    (-7573.795, 0.431, None),
    (101.154, 5.394, 1.834),
    (48.453, 8.464, None),
    (70.767, 4.746, 1.63854),  # 5
    (38.676, 17.393, None),
    (-4507.249, 4.315, 1.56883),
    (63.549, 6.595, None),
    (120.137, 17.259, 1.68893),
    (-243.899, 0.647, None),  # 10
    (92.382, 43.504, 1.51633),
    (-65.531, 19.57, None),
    (747.212, 10.742, 1.713),
    (-36.074, 3.236, 1.834),
    (109.879, 2.242, None),  # 15
    (-790.431, 6.362, 1.713),
    (-67.993, 159.302907, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4660940A/example-5")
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
