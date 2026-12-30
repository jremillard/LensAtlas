"""Copying lens, 8 elements, 100 mm, f/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (21.434, 6.161, 1.741),  # 1
    (29.285, 0.209, None),
    (18.337, 2.001, 1.71736),
    (14.334, 5.219, None),
    (98.276, 2.067, 1.4645),  # 5
    (-146.801, 1.959, 1.70154),
    (410.284, 3.332, None),
    (INF, 3.332, None),
    (-410.284, 1.959, 1.70154),
    (146.801, 2.067, 1.4645),  # 10
    (-98.276, 5.219, None),
    (-14.334, 2.001, 1.71736),
    (-18.337, 0.209, None),
    (-29.285, 6.161, 1.741),
    (-21.434, 177.147, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4738517A/example-6")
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
