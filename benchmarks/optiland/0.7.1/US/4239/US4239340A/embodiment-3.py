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
    (31.227, 1.493, 1.7425),  # 1
    (17.578, 3.56, None),
    (41.296, 6.087, 1.5927),
    (-53.113, 1.493, 1.7725),
    (18.619, 11.551, 1.5814),  # 5
    (-25.868, 1.149, None),
    (-29.543, 1.493, 1.744),
    (-780.34, 8.494, None),
    (-83.436, 10.566, 1.5111),
    (-22.31, 0.172, None),  # 10
    (-82.122, 1.723, 1.8074),
    (412.76, -154.26481, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4239340A/embodiment-3")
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
