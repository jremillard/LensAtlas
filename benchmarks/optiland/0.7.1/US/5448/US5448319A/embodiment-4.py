"""Camera lens, 5 elements, 7 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.35  # no value depends on it

ROWS = [  # radius, thickness, index
    (10.2417, 1.0, 1.7725),  # 1
    (3.3641, 1.2, None),
    (INF, 6.7, 1.8061),
    (INF, 0.5371, None),
    (-69.968, 4.3065, 1.51633),  # 5
    (-6.2235, 2.7619, None),
    (13.5946, 3.0, 1.51633),
    (-19.1745, 0.2, None),
    (33.1266, 4.0, 1.51633),
    (-7.1296, 1.5, 1.80518),  # 10
    (-78.1103, 2.62, None),
    (INF, 1.6, 1.51633),
    (INF, 4.4, 1.54771),
    (INF, 0.6, None),
    (INF, 1.31, 1.48749),  # 15
    (INF, 1.000132, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-4")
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
