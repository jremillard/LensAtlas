"""Eyepiece, 6 elements, 20 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-69.275, 5.2, 1.58913),  # 1
    (-20.446, 2.151, None),
    (-24.758, 2.393, 1.71736),
    (35.532, 0.0, None),
    (35.532, 8.337, 1.58913),  # 5
    (-29.873, 0.515, None),
    (61.318, 4.693, 1.58913),
    (-88.652, 0.515, None),
    (23.412, 7.052, 1.58913),
    (-51.48, 0.0, None),  # 10
    (-51.48, 1.544, 1.64769),
    (INF, 14.008323, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6166861A/table-iv")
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
