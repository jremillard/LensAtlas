"""Reproduction lens, 6 elements, 37.73 mm, f/5.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (15.228, 4.6, 1.6968),  # 1
    (22.436, 0.69, None),
    (-34.673, 3.0, 1.76182),
    (104.232, 0.3, None),
    (INF, 1.0, None),  # 5
    (23.426, 5.33, 1.7725),
    (-19.261, 0.44, None),
    (-11.557, 4.44, 1.74077),
    (-13.679, 5.69, None),
    (-14.058, 1.5, 1.60342),  # 10
    (-19.517, 1.76, None),
    (-10.343, 1.8, 1.61293),
    (-20.413, 2.3, None),
    (INF, 1.0, 1.51633),
    (INF, 1.3, None),  # 15
    (INF, 0.7, 1.51633),
    (INF, 17.581044, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606207B2/embodiment-4")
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
