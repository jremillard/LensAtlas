"""Endoscope objective, 5 elements, 1 mm, f/4.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.049  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.1944, 1.883),  # 1
    (0.6964, 0.6552, None),
    (INF, 0.486, 1.53172),
    (INF, 0.319, None),
    (-10.1955, 0.8448, 1.68893),  # 5
    (-1.1752, 0.4423, 1.51633),
    (-1.6858, 0.2914, None),
    (9.7282, 1.2258, 1.618),
    (-1.022, 0.1065, 1.84666),
    (-2.0389, 0.2078, None),  # 10
    (INF, 0.1215, 1.51633),
    (INF, 4.4957, 1.8061),
    (INF, 0.5537702, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-3")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)]))
print(json.dumps(out))
