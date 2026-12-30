"""Camera lens, 14 elements, 392.8801 mm, f/5.7. Optiland 0.7.1.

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
    (131.613, 9.2, 1.48749),  # 1
    (-219.056, 1.0, None),
    (108.295, 6.5, 1.43875),
    (970.501, 2.5, None),
    (-297.101, 3.7, 1.7859),  # 5
    (192.71, 52.5, None),
    (73.951, 6.0, 1.497),
    (1533.077, 0.3, None),
    (68.549, 3.5, 1.60311),
    (46.086, 27.5, None),  # 10
    (232.876, 2.6, 1.80518),
    (-1202.204, 2.0, 1.6968),
    (72.946, 35.0, None),
    (47.733, 1.7, 1.84666),
    (31.099, 6.0, 1.51823),  # 15
    (6263.704, 7.0, None),
    (83.176, 3.5, 1.84666),
    (-116.282, 1.5, 1.6968),
    (32.865, 4.7, None),
    (-63.126, 1.5, 1.7725),  # 20
    (130.872, 2.0, None),
    (65.786, 8.0, 1.6968),
    (-35.032, 1.8, 1.834),
    (-82.833, 110.0116, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618197B1/example-3")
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
