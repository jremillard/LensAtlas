"""Camera lens with exchangeable component, 9 elements, 58.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (31.046, 1.3, 1.80518),  # 1
    (19.417, 2.886, 1.60311),
    (32.107, 0.15, None),
    (15.894, 4.313, 1.6968),
    (47.193, 11.661, None),  # 5
    (-29.531, 2.0, 1.54869),
    (-9.021, 0.8, 1.6968),
    (41.549, 2.2, None),
    (45.049, 1.3, 1.5927),
    (20.708, 2.993, 1.7725),  # 10
    (-38.312, 6.398, None),
    (-10.567, 1.7, 1.59551),
    (-13.554, 0.15, None),
    (62.783, 3.0, 1.6968),
    (66.311, 18.34138, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4466707A/embodiment-5-longer")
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
