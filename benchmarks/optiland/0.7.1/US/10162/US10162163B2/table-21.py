"""Reproduction lens for a close object, 11 elements, 13.26 mm, magnification 0.8, NA 0.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.66  # no value depends on it
DISTANCE = 17.4472  # of the object

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 6.00125e-05, 0.0),
    13: (-0.579, -5.74141e-05, 0.0),
    14: (0.0, 7.19502e-05, 0.0),
    19: (0.0, 0.000580084, 0.0),
    20: (0.0, 1.02743e-05, -9.27668e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.335, 1.0, 1.72503),  # 1
    (14.07, 3.48, 1.67117),
    (99.957, 2.44, None),
    (40.804, 3.54, 1.497),
    (-18.956, 9.61, None),  # 5
    (11.976, 3.07, 1.618),
    (-12.669, 0.7, 1.71736),
    (15.989, 0.77, None),
    (INF, 3.12, None),
    (-13.213, 2.0, 1.61743),  # 10
    (20.439, 3.5, 1.65472),
    (-20.352, 0.91, None),
    (15.684, 4.5, 1.497),
    (-19.173, 0.5, None),
    (18.461, 4.48, 1.864),  # 15
    (-35.815, 0.86, None),
    (-47.078, 0.72, 1.55923),
    (16.643, 2.37, None),
    (-8.191, 0.7, 1.53368),
    (14.018, 3.0, None),  # 20
    (INF, 0.3, 1.5164),
    (INF, 1.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-21")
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
radius, thickness, index = ROWS[16]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[18]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
print(json.dumps(out))
