"""Reproduction lens for a close object, 14 elements, 46.48 mm, magnification 0.4, NA 0.05. Optiland 0.7.1.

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
DISTANCE = 76.1858  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 8.13136e-06, -5.31392e-09, 0.0),
    6: (0.0, 1.4426e-05, 2.49441e-10, 0.0),
    13: (0.0, -1.27107e-05, -7.33241e-09, 0.0),
    14: (-0.873, 3.56248e-06, -1.73093e-09, 0.0),
    18: (-12.398, 2.8762e-06, 8.91012e-09, 0.0),
    19: (0.0, -9.51161e-06, 2.46205e-10, 0.0),
    24: (0.0, -5.8315e-06, 0.0, 0.0),
    25: (0.0, 2.5984e-06, 0.0, 0.0),
    26: (0.108, 3.78586e-05, -1.58747e-08, 0.0),
    27: (0.0, -1.66449e-05, 1.44247e-08, -1.2986e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (809.519, 15.5, 1.73077),  # 1
    (-211.448, 1.75, None),
    (-182259.026, 12.52, 1.62041),
    (-155.307, 53.42, None),
    (-35.463, 1.53, 1.5836),  # 5
    (99.984, 5.96, None),
    (63.281, 5.91, 1.497),
    (-55.037, 15.25, None),
    (87.469, 3.37, 1.84666),
    (-70.15, 1.65, 1.72047),  # 10
    (33.296, 1.39, None),
    (INF, 0.25, None),
    (27.96, 4.57, 1.53366),
    (-33.555, 0.1, None),
    (-66.002, 2.53, 1.72047),  # 15
    (25.355, 4.02, 1.618),
    (216.0, 0.1, None),
    (96.15, 4.11, 1.497),
    (-59.233, 1.94, None),
    (23.183, 5.11, 1.72),  # 20
    (125.863, 1.18, None),
    (85.26, 1.64, 1.58313),
    (15.736, 11.63, None),
    (-196.157, 3.95, 1.53366),
    (-71.846, 11.15, None),  # 25
    (-19.319, 5.0, 1.53366),
    (-248.081, 3.45, None),
    (INF, 0.3, 1.51633),
    (INF, 0.7, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-7")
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
