"""Laser scanning lens, 6 elements, 749.92 mm, f/50. Optiland 0.7.1.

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
    (-118.307, 12.2, 1.63854),  # 1
    (-758.972, 12.83, None),
    (-267.384, 34.29, 1.48749),
    (-184.928, 6.53, None),
    (1246.961, 48.52, 1.6968),  # 5
    (-219.951, 44.16, None),
    (1221.674, 31.57, 1.48749),
    (-519.997, 31.41, None),
    (-226.019, 14.0, 1.74),
    (-568.064, 728.5, None),  # 10
    (875.046, 89.82, 1.51633),
    (INF, 129.1759, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4863250A/example-5")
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
