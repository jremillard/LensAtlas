"""Endoscope objective, 5 elements, 0.727 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.036  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.08, 1.51633),  # 1
    (0.44, 0.2239, None),
    (0.5969, 0.199, 1.78472),
    (INF, 0.0155, None),
    (INF, 0.08, 1.51633),  # 5
    (INF, 0.04, None),
    (-0.7168, 0.06, 1.78472),
    (0.2927, 0.2882, 1.6968),
    (-0.5898, 0.3002, None),
    (1.0095, 0.8185, 1.72916),  # 10
    (INF, 0.1601, 1.54814),
    (INF, 0.3202, 1.514),
    (INF, 0.1501, 1.497),
    (INF, 0.037, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6206825B1/embodiment-7")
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
