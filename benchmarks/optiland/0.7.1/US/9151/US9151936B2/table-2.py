"""Inspection zoom system, second example, 16 to 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 5000.0  # of the object

POSITIONS = {  # d3, d4, d9, d17, d20
    1: (4.31, 7.4, 80.43, 3.36, 48.14),
    2: (4.31, 85.83, 2.0, 47.89, 3.61),
}


def rows(d3, d4, d9, d17, d20):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (105.075, 8.5, 1.5302),  # 1
        (-67.802, 3.5, 1.6588),
        (-190.197, d3, None),
        (INF, d4, None),
        (116.315, 2.5, 1.4398),  # 5
        (27.98, 3.32, None),
        (-35.992, 2.0, 1.694),
        (18.836, 3.8, 1.7254),
        (273.846, d9, None),
        (29.853, 4.9, 1.4879),  # 10
        (-393.855, 0.1, None),
        (87.218, 2.5, 1.8881),
        (20.982, 4.8, 1.4879),
        (-183.042, 0.1, None),
        (67.313, 2.5, 1.8881),  # 15
        (1451.71, 1.0, None),
        (INF, d17, None),
        (-45.316, 3.8, 1.7254),
        (-13.143, 2.0, 1.6808),
        (50.479, d20, None),  # 20
        (133.354, 2.5, 1.7434),
        (79.34, 3.2, 1.4398),
        (-114.586, 75.0, None),
        (172.777, 7.9, 1.4879),
        (-43.089, 3.5, 1.5259),  # 25
        (-143.283, 176.39, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151936B2/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
