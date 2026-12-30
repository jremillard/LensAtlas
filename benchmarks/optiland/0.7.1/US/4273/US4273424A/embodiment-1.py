"""Camera lens, 9 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (51.854, 7.129, 1.51633),  # 1
    (INF, 0.1, None),
    (35.791, 15.362, 1.51633),
    (41.845, 3.648, None),
    (-294.05, 1.5, 1.6727),  # 5
    (24.728, 1.969, None),
    (29.724, 1.489, 1.51633),
    (13.733, 0.937, None),
    (13.877, 5.677, 1.51633),
    (INF, 1.0, None),  # 10
    (INF, 1.75, 1.60311),
    (8.0, 5.5, 1.58913),
    (33.211, 3.371, None),
    (61.089, 2.837, 1.7725),
    (-27.635, 1.0, 1.54072),  # 15
    (-240.19, 59.817725, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4273424A/embodiment-1")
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
