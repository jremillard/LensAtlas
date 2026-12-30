"""Endoscope objective, 11 elements, 1.1 mm, f/11.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.055  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2701, 1.883),  # 1
    (0.552, 0.3339, None),
    (INF, 0.2161, 1.52287),
    (INF, 0.0982, None),
    (1.8909, 0.2701, 1.883),  # 5
    (INF, 0.0124, 1.524),
    (-5.4025, 0.1351, 1.56384),
    (5.4025, 0.0124, 1.524),
    (INF, 0.054, 1.74),
    (INF, 0.0, None),  # 10
    (INF, 0.054, 1.74),
    (INF, 0.0124, 1.524),
    (-5.4025, 0.1351, 1.56384),
    (5.4025, 0.0124, 1.524),
    (INF, 0.4118, 1.883),  # 15
    (-1.2651, 0.073, None),
    (INF, 0.2161, 1.52287),
    (INF, 0.0162, None),
    (INF, 0.335, 1.51399),
    (INF, 0.223, None),  # 20
    (7.9626, 0.7982, 1.755),
    (-0.774, 0.242, 1.84666),
    (INF, 0.6194, None),
    (INF, 0.0, None),
    (INF, 0.5402, 1.51633),  # 25
    (INF, 0.6753, 1.52287),
    (INF, -0.021115, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6582362B2/embodiment-7")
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
