"""Reproduction lens for a close object, 10 elements, 13.1 mm, magnification 0.81, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.66  # no value depends on it
DISTANCE = 17.9411  # of the object

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 4.08312e-05, -1.88966e-08),
    12: (-0.579, -2.47611e-05, 2.78355e-07),
    13: (0.0, 0.000152112, -1.20062e-07),
    17: (0.0, -0.000103934, 2.50226e-06),
    18: (0.0, 0.000308242, 7.28592e-06),
    19: (0.0, -0.000223467, 2.738e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (52.075, 4.41, 1.8086),  # 1
    (-41.203, 0.74, None),
    (93.85, 2.85, 1.497),
    (-27.831, 5.97, None),
    (11.037, 3.94, 1.618),  # 5
    (-17.959, 1.01, 1.71736),
    (9.255, 1.71, None),
    (INF, 1.13, None),
    (-7.786, 1.5, 1.62588),
    (14.384, 3.5, 1.6779),  # 10
    (-14.292, 0.1, None),
    (11.464, 4.37, 1.497),
    (-15.725, 2.08, None),
    (20.07, 4.27, 1.76182),
    (-66.782, 0.88, None),  # 15
    (-32.952, 1.53, 1.53368),
    (-30.112, 1.68, None),
    (-7.257, 0.7, 1.53368),
    (15.178, 3.0, None),
    (INF, 0.3, 1.5164),  # 20
    (INF, 1.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-22")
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
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
print(json.dumps(out))
