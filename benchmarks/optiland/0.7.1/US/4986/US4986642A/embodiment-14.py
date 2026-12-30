"""Endoscope objective, 7 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1846, 1.883),  # 1
    (0.7814, 1.1864, None),
    (10.8176, 0.3725, 1.7859),
    (1.2548, 0.9228, 1.64769),
    (-1.6224, 0.1318, None),  # 5
    (INF, 0.2636, 1.51633),
    (INF, 0.3427, None),
    (4.0013, 0.3691, 1.53256),
    (-0.9441, 0.1318, 1.84666),
    (-1.5897, 0.0264, None),  # 10
    (1.8567, 0.4214, 1.72916),
    (-1.5819, 0.132, 1.72825),
    (1.2837, 0.4746, None),
    (INF, 0.9228, 1.54869),
    (INF, 2.0348, 1.6968),  # 15
    (INF, 0.0005, None),
    (INF, 0.2853, 1.6968),
    (INF, 0.0004, None),
    (INF, 0.1318, 1.51633),
    (INF, -0.1758916, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-14")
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
