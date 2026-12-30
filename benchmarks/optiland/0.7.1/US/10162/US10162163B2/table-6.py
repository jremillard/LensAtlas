"""Reproduction lens for a close object, 14 elements, 45.88 mm, magnification 0.4, NA 0.05. Optiland 0.7.1.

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
DISTANCE = 70.0832  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 8.30055e-06, -5.54126e-09, 0.0),
    6: (0.0, 1.53178e-05, 1.08291e-10, 0.0),
    13: (0.0, -9.32884e-06, 1.18578e-09, 0.0),
    14: (-1.053, 4.08045e-06, 4.95261e-11, 0.0),
    18: (-18.602, 2.87116e-06, -4.65144e-09, 0.0),
    19: (0.0, -9.57505e-06, 4.22772e-10, 0.0),
    24: (0.0, -6.32628e-06, 0.0, 0.0),
    25: (0.0, 4.60539e-06, 0.0, 0.0),
    26: (0.232, 2.93882e-05, -1.18611e-08, 0.0),
    27: (0.0, -1.9689e-05, 3.44237e-09, -7.42664e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1574.091, 15.27, 1.73077),  # 1
    (-188.507, 1.5, None),
    (-66763.325, 12.08, 1.62041),
    (-154.464, 55.5, None),
    (-32.334, 1.52, 1.5836),  # 5
    (113.928, 6.45, None),
    (58.638, 5.37, 1.497),
    (-55.039, 11.66, None),
    (96.85, 3.32, 1.84666),
    (-62.731, 1.75, 1.72047),  # 10
    (34.937, 1.31, None),
    (INF, 0.97, None),
    (28.847, 4.81, 1.53366),
    (-32.529, 0.1, None),
    (-57.29, 3.42, 1.72047),  # 15
    (27.067, 4.5, 1.618),
    (510.324, 0.1, None),
    (83.849, 4.32, 1.497),
    (-62.852, 1.44, None),
    (23.697, 5.27, 1.72),  # 20
    (113.073, 1.19, None),
    (102.126, 1.65, 1.58313),
    (16.6, 11.6, None),
    (-275.425, 3.98, 1.53366),
    (-79.53, 11.13, None),  # 25
    (-20.965, 5.0, 1.53366),
    (-1581.442, 3.39, None),
    (INF, 0.3, 1.51633),
    (INF, 0.7, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
print(json.dumps(out))
