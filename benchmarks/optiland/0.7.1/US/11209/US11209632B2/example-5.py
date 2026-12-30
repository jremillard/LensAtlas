"""Projection lens, 7 elements, 31.8 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-3950.0, 4.5, 1.51742),  # 1
    (-48.797, 0.7, None),
    (22.6, 4.8, 1.717),
    (239.2, 1.54, None),
    (-94.369, 8.59, 1.57501),  # 5
    (9.241, 4.44, None),
    (INF, 1.7, None),
    (-13.789, 8.69, 1.8044),
    (-18.268, 4.23, None),
    (23.198, 5.0, 1.497),  # 10
    (-37.5, 0.7, None),
    (39.889, 1.0, 1.71736),
    (14.616, 5.9, None),
    (25.759, 9.25, 1.59522),
    (-32.654, 1.41, None),  # 15
    (INF, 20.0, 1.58913),
    (INF, 6.0, None),
    (INF, 1.1, 1.51823),
    (INF, 3.95, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11209632B2/example-5")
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
