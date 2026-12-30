"""Inspection zoom system, first example, 16 to 1. Optiland 0.7.1.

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

POSITIONS = {  # d5, d6, d11, d17, d20
    1: (7.17, 0.0, 57.0, 3.0, 64.0),
    2: (7.17, 55.2, 1.8, 61.73, 5.27),
}


def rows(d5, d6, d11, d17, d20):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (57.576, 2.0, 1.7254),  # 1
        (37.013, 7.0, 1.5302),
        (2214.3, 0.1, None),
        (74.931, 6.5, 1.7545),
        (76.45, d5, None),  # 5
        (INF, d6, None),
        (-193.73, 2.2, 1.4879),
        (24.019, 5.23, None),
        (-77.997, 1.8, 1.6203),
        (17.841, 4.5, 1.7254),  # 10
        (65.137, d11, None),
        (39.228, 1.8, 1.8063),
        (25.976, 7.0, 1.4398),
        (-58.156, 0.1, None),
        (64.554, 3.0, 1.4398),  # 15
        (-172.37, 0.3, None),
        (INF, d17, None),
        (-33.59, 3.2, 1.7254),
        (-14.935, 1.5, 1.6203),
        (74.944, d20, None),  # 20
        (555.55, 3.0, 1.4398),
        (-32.737, 2.0, 1.7584),
        (-53.246, 71.5, None),
        (35.563, 10.28, 1.6229),
        (-131.46, 7.26, 1.8083),  # 25
        (34.476, 9.2, None),
        (88.532, 8.15, 1.6229),
        (-199.53, 150.0, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151936B2/table-1")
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
