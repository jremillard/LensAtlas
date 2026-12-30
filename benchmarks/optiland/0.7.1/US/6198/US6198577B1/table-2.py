"""Lens for reading multiwell plates, telecentric on both sides, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 25.0  # of the object

ROWS = [  # radius, thickness, index
    (762.2032, 18.00098, 1.5168),  # 1
    (-1583.1058, 315.2902, None),
    (-2239.899, 19.99996, 1.5168),
    (-469.4682, 98.4758, None),
    (736.3968, 22.9997, 1.65113),  # 5
    (-499.9228, 8.128, None),
    (176.2252, 25.00122, 1.65113),
    (673.1, 0.9906, None),
    (67.1576, 31.2293, 1.77314),
    (76.8096, 0.0, None),  # 10
    (76.8096, 8.20928, 1.84666),
    (39.7256, 39.0652, None),
    (INF, 18.669, None),
    (-46.6344, 5.66928, 1.84666),
    (360.9848, 0.0, None),  # 15
    (360.9848, 38.28034, 1.77314),
    (-70.5104, 2.4384, None),
    (167.3606, 33.10128, 1.6968),
    (-210.4136, 3.048, None),
    (71.0692, 27.0002, 1.6968),  # 20
    (265.811, 2.0828, None),
    (131.953, 25.00122, 1.5168),
    (196.9008, 7.112, None),
    (-183.7944, 5.00126, 1.8061),
    (INF, 12.68976, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6198577B1/table-2")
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
