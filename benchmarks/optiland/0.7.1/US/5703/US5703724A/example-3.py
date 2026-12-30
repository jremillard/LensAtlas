"""Endoscope objective, 0.5 mm, F/5.6, 91 degrees, four single lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.025  # no value depends on it

ROWS = [  # radius, thickness, index
    (11.9586, 0.2072, 1.883),  # 1
    (0.338, 0.1189, None),
    (4.1222, 0.9816, 1.80518),
    (INF, 0.0296, None),
    (INF, 0.3558, 1.6968),  # 5
    (-0.6681, 0.0602, None),
    (2.8365, 0.356, 1.62041),
    (-4.022, 1.3957, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703724A/example-3")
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
