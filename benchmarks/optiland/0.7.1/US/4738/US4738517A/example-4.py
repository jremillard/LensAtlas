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
    (20.423, 4.969, 1.741),  # 1
    (26.681, 0.113, None),
    (17.448, 2.0, 1.71736),
    (13.949, 5.115, None),
    (92.403, 2.051, 1.4645),  # 5
    (-111.971, 2.762, 1.6393),
    (370.106, 3.08, None),
    (INF, 3.08, None),
    (-370.106, 2.762, 1.6393),
    (111.971, 2.051, 1.4645),  # 10
    (-92.403, 5.115, None),
    (-13.949, 2.0, 1.71736),
    (-17.448, 0.113, None),
    (-26.681, 4.969, 1.741),
    (-20.423, 178.977664, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4738517A/example-4")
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
