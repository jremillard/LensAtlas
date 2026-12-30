"""Camera lens, 9 elements, 27.8 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.591, 1.3, 1.4931),  # 1
    (-207.339, 0.1, None),
    (8.737, 1.4, 1.4931),
    (34.207, 0.1, None),
    (7.341, 1.1, 1.72),  # 5
    (15.351, 0.3, None),
    (23.959, 0.8, 1.721),
    (4.826, 2.0, None),
    (INF, 1.9, None),
    (59.048, 1.1, 1.7552),  # 10
    (-12.134, 0.45, 1.72),
    (11.119, 1.0, None),
    (16.168, 0.45, 1.58144),
    (7.363, 5.0, None),
    (9.974, 1.1, 1.48749),  # 15
    (-35.92, 2.0, None),
    (INF, 4.3, 1.5168),
    (INF, 0.2, None),
    (INF, 0.8, 1.7545),
    (-33.333, 0.400878, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999324A/embodiment-6")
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
