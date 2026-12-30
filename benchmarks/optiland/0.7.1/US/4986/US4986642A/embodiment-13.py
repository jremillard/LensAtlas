"""Endoscope objective, 5 elements, 1 mm, f/6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1173, 1.883),  # 1
    (0.5713, 0.4774, None),
    (1.4113, 0.4928, 1.51742),
    (-1.0827, 0.0705, None),
    (INF, 0.6102, 1.51633),  # 5
    (INF, 0.2323, None),
    (2.5203, 0.1619, 1.72825),
    (0.8214, 0.3755, 1.72916),
    (-0.9814, 0.1643, None),
    (-0.7474, 0.1173, 1.78472),  # 10
    (-1.9794, 0.0939, None),
    (INF, 0.8214, 1.56138),
    (INF, 0.2347, 1.51633),
    (INF, 1.2204, 1.51633),
    (INF, -0.141968, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-13")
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
