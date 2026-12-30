"""Endoscope objective, 7 elements, 1 mm, f/6.96. Optiland 0.7.1.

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
    (INF, 0.2115, 1.7682),  # 1
    (10.3168, 0.203, None),
    (INF, 0.1692, 1.8044),
    (0.5041, 0.2538, None),
    (INF, 1.7071, 1.788),  # 5
    (INF, 2.4155, 1.788),
    (-1.761, 0.1816, None),
    (3.7237, 1.1223, 1.60311),
    (-1.3304, 0.7614, 1.84666),
    (-5.5838, 1.0873, None),  # 10
    (-1.8371, 1.3562, 1.64769),
    (INF, 0.8857, 1.7725),
    (-2.7747, 1.67509, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-26")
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
