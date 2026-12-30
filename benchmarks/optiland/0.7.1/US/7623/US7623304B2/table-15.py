"""Projection lens, 12 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (31.028, 1.2, 1.8061),  # 1
    (14.566, 5.64, None),
    (-248.6, 3.32, 1.8061),
    (-38.489, 0.2, None),
    (-619.883, 1.2, 1.8042),  # 5
    (15.843, 9.29, None),
    (-229.466, 6.74, 1.7725),
    (-35.892, 2.32, None),
    (-19.182, 3.52, 1.48749),
    (-15.943, 11.11, None),  # 10
    (43.293, 2.69, 1.84666),
    (160.741, 11.51, None),
    (-46.738, 2.22, 1.7995),
    (18.13, 15.57, 1.5168),
    (-46.308, 0.2, None),  # 15
    (35.948, 5.73, 1.48749),
    (-34.057, 0.2, None),
    (35.469, 1.2, 1.84666),
    (19.681, 1.29, None),
    (28.365, 4.54, 1.48749),  # 20
    (-153.336, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6283581, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-15")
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
