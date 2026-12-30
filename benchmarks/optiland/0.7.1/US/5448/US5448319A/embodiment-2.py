"""Camera lens, 5 elements, 7 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

ROWS = [  # radius, thickness, index
    (70.1908, 1.0, 1.6968),  # 1
    (4.9513, 2.5481, None),
    (INF, 6.72, 1.8061),
    (INF, 1.0, None),
    (INF, 0.0, None),  # 5
    (18.2502, 2.2548, 1.68893),
    (-9.1197, 0.2, None),
    (7.2655, 2.824, 1.51633),
    (-6.4272, 2.5415, 1.80518),
    (5.9255, 1.7694, None),  # 10
    (20.6717, 2.2502, 1.6968),
    (-8.2429, 4.6099, None),
    (INF, 4.53, 1.54771),
    (INF, 0.8, 1.5242),
    (INF, 1.000331, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-2")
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
