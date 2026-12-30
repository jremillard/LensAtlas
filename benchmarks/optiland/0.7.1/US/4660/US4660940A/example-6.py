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
    (603.962, 9.62, 1.51633),  # 1
    (6980.549, 0.431, None),
    (124.651, 5.393, 1.834),
    (52.228, 10.828, None),
    (102.958, 4.745, 1.6968),  # 5
    (49.253, 11.842, None),
    (221.177, 4.314, 1.6968),
    (62.62, 8.412, None),
    (129.42, 26.315, 1.68893),
    (-273.215, 0.647, None),  # 10
    (93.763, 37.704, 1.51633),
    (-76.867, 25.043, None),
    (232.849, 15.832, 1.713),
    (-37.875, 3.236, 1.834),
    (100.301, 2.804, None),  # 15
    (-330.003, 7.593, 1.713),
    (-65.832, 156.7816, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4660940A/example-6")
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
