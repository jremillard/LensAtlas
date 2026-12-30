"""Reproduction lens for a close object, 14 elements, 43.17 mm, magnification 0.43, NA 0.09. Optiland 0.7.1.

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
DISTANCE = 60.0237  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 9.85445e-06, -7.07014e-09, 0.0),
    6: (0.991, 1.57913e-05, 1.95861e-09, 0.0),
    13: (0.0, -1.05103e-05, 3.4544e-09, 0.0),
    14: (-0.274, 2.79279e-06, 1.46711e-09, 0.0),
    18: (-0.233, 5.27095e-06, 9.84958e-10, 0.0),
    19: (-23.478, -4.18438e-06, 1.12794e-08, 0.0),
    24: (38.739, -1.06404e-05, 0.0, 0.0),
    25: (0.0, -5.02093e-06, 0.0, 0.0),
    26: (-0.052, 2.79272e-05, 4.91374e-09, 0.0),
    27: (0.0, -2.08432e-05, 2.73821e-08, -8.44032e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (785.203, 17.18, 1.73077),  # 1
    (-184.196, 1.93, None),
    (-2678.237, 12.98, 1.62041),
    (-145.494, 50.67, None),
    (-30.827, 1.51, 1.5836),  # 5
    (95.512, 7.59, None),
    (53.15, 7.49, 1.497),
    (-52.675, 8.62, None),
    (146.229, 4.61, 1.84666),
    (-47.03, 1.5, 1.72047),  # 10
    (38.883, 2.25, None),
    (INF, -1.67, None),
    (27.718, 6.8, 1.53366),
    (-32.871, 0.1, None),
    (-44.072, 1.5, 1.72047),  # 15
    (33.967, 5.2, 1.618),
    (-362.839, 0.1, None),
    (51.346, 5.9, 1.497),
    (-80.998, 0.9, None),
    (26.33, 5.8, 1.72),  # 20
    (77.752, 1.22, None),
    (96.582, 1.67, 1.58313),
    (17.842, 12.03, None),
    (-100.399, 3.8, 1.53366),
    (-46.976, 11.29, None),  # 25
    (-20.198, 5.0, 1.53366),
    (2674.981, 3.04, None),
    (INF, 0.3, 1.51633),
    (INF, 0.7, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10162163B2/table-3")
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
