"""Projection lens, 13 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.011, 1.2, 1.84666),  # 1
    (14.637, 5.49, None),
    (3007.364, 3.38, 1.8061),
    (-43.854, 0.2, None),
    (-187.654, 1.2, 1.72916),  # 5
    (17.732, 2.24, None),
    (82.098, 1.2, 1.84666),
    (26.749, 7.56, None),
    (-1883.359, 3.27, 1.62004),
    (-38.248, 5.78, None),  # 10
    (-16.753, 3.39, 1.497),
    (-15.513, 1.06, None),
    (59.742, 4.42, 1.72825),
    (-79.227, 20.38, None),
    (-31.526, 1.2, 1.8042),  # 15
    (19.091, 5.02, 1.497),
    (-30.096, 7.32, None),
    (47.623, 5.98, 1.497),
    (-25.64, 0.2, None),
    (39.941, 1.2, 1.8061),  # 20
    (16.111, 6.97, 1.48749),
    (-157.027, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),  # 25
    (INF, 0.643467, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-8")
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
