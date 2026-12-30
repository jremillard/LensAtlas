"""Converter lens, 7 elements, -100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (27.244, 1.423, 1.7425),  # 1
    (16.142, 2.955, None),
    (29.602, 5.8, 1.5927),
    (-37.279, 1.094, None),
    (-34.6, 1.423, 1.7725),  # 5
    (24.1, 1.094, None),
    (31.412, 7.114, 1.5407),
    (-30.818, 1.094, None),
    (-40.34, 1.423, 1.744),
    (73.653, 6.909, None),  # 10
    (-340.74, 10.397, 1.4875),
    (-20.041, 0.164, None),
    (-99.818, 1.642, 1.805),
    (342.01, -156.399124, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4239340A/embodiment-2")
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
