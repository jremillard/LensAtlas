"""Camera lens, 7 elements, 6.2 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.31  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.22, 0.8, 1.79952),  # 1
    (23.087, 0.1, None),
    (2.476, 0.4, 1.7725),
    (2.961, 0.25, None),
    (15.216, 0.15, 1.80518),  # 5
    (1.868, 0.5, None),
    (INF, 0.7, None),
    (-1.515, 0.25, 1.5834),
    (-1.665, 0.1, None),
    (13.547, 0.65, 1.6968),  # 10
    (-4.548, 0.5, None),
    (INF, 3.6, 1.5168),
    (INF, 0.2, None),
    (INF, 0.8, 1.7545),
    (-10.87, 0.300398, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999324A/embodiment-1")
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
