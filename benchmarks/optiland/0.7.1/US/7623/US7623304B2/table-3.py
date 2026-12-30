"""Projection lens, 12 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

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
    (30.26, 1.2, 1.834),  # 1
    (14.55, 5.34, None),
    (746.768, 3.69, 1.51742),
    (-36.892, 0.2, None),
    (556.942, 1.2, 1.8042),  # 5
    (19.974, 2.25, None),
    (75.049, 1.2, 1.8042),
    (28.881, 6.41, None),
    (107.803, 4.4, 1.54072),
    (-33.114, 2.42, None),  # 10
    (-18.186, 3.42, 1.48749),
    (-15.806, 10.32, None),
    (46.393, 3.0, 1.80518),
    (486.433, 15.5, None),
    (-44.724, 2.29, 1.834),  # 15
    (31.561, 0.62, None),
    (50.917, 3.95, 1.48749),
    (-30.001, 7.74, None),
    (38.277, 5.71, 1.48749),
    (-32.416, 0.2, None),  # 20
    (39.538, 1.2, 1.8061),
    (16.175, 6.72, 1.48749),
    (-197.49, 34.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6375022, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623304B2/table-3")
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
