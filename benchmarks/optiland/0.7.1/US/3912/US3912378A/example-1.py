"""Microscope objective, 10 elements, 1.753 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.088  # no value depends on it

ROWS = [  # radius, thickness, index
    (-4.239, 1.47, 1.56444),  # 1
    (-7.328, 0.98, 1.45609),
    (7.852, 2.29, 1.57957),
    (-6.435, 0.62, None),
    (6.645, 0.5, 1.6134),  # 5
    (3.518, 2.75, 1.43389),
    (-4.68, 0.5, 1.6134),
    (-59.153, 0.32, None),
    (3.2, 2.57, 1.43389),
    (-4.75, 0.51, 1.58904),  # 10
    (180.954, 0.13, None),
    (1.415, 0.98, 1.43389),
    (2.249, 0.025, None),
    (0.785, 0.82, 1.52542),
    (INF, 0.1732, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3912378A/example-1")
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
