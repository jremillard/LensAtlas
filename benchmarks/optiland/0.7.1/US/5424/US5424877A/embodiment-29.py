"""Endoscope objective, 7 elements, 1 mm, f/6.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2128, 1.7682),  # 1
    (7.7761, 0.2043, None),
    (INF, 0.1702, 1.8044),
    (0.5628, 0.2553, None),
    (INF, 0.4043, 1.788),  # 5
    (INF, 0.0477, None),
    (INF, 1.1018, 1.788),
    (INF, 2.5561, 1.788),
    (-1.9303, 0.128, None),
    (3.4711, 1.1916, 1.60311),  # 10
    (-1.7822, 0.4257, 1.84666),
    (-3.2985, 0.9362, None),
    (-1.2017, 1.2461, 1.78472),
    (INF, 0.78, 1.713),
    (-2.0041, 1.68415, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-29")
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
