"""Laser scanning lens, 6 elements, 750.33 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-110.0, 12.0, 1.62299),  # 1
    (-715.309, 13.93, None),
    (-290.131, 42.0, 1.58913),
    (-195.187, 2.01, None),
    (1401.966, 39.76, 1.48749),  # 5
    (-216.558, 6.23, None),
    (1302.92, 37.52, 1.48749),
    (-340.807, 100.58, None),
    (-227.177, 14.0, 1.74),
    (-445.519, 680.36, None),  # 10
    (914.474, 85.7, 1.51633),
    (INF, 131.0329, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863250A/example-6")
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
