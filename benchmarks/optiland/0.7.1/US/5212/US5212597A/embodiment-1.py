"""Projection lens for a television tube, 139.1 mm, F/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3354.2  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.606242e-07, -7.806872e-12, -9.3519385e-16, -1.9190193e-19),
    2: (0.0, 1.213403e-08, 3.194484e-12, -5.5065225e-16, -1.1060835e-19),
    3: (0.0, 5.9017775e-07, -7.8752571e-11, 6.8398328e-15, -1.6511343e-19),
    4: (0.0, 4.2028291e-07, -7.3297978e-11, 6.3950345e-15, -2.4603407e-19),
    12: (0.0, -7.6099417e-07, 3.1140158e-11, -7.5808536e-16, 3.217374e-21),
    13: (0.0, -4.3355388e-07, -1.2283814e-11, 3.5347121e-14, -1.149448e-17),
    14: (0.0, 1.3433345e-07, -1.7046733e-10, 9.3630054e-14, -1.9715514e-17),
    15: (0.0, 8.1380438e-09, -3.4878685e-11, 4.6155057e-15, 3.7494914e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (255.51, 9.0, 1.49217),  # 1
    (-10000.0, 33.49, None),
    (-108.45, 8.0, 1.49217),
    (-107.35, 17.15, None),
    (-263.04, 4.5, 1.60647),  # 5
    (158.17, 1.36, None),
    (142.76, 26.95, 1.62549),
    (-354.38, 6.66, None),
    (102.79, 38.8, 1.61758),
    (-165.82, 4.75, 1.77901),  # 10
    (-510.42, 32.51, None),
    (-424.15, 7.0, 1.49217),
    (-255.18, 37.24, None),
    (-60.054, 4.9, 1.49217),
    (-5112.37, 5.4, None),  # 15
    (INF, 6.5, 1.54212),
    (INF, 4.81, 1.43),
    (INF, 5.75, 1.57125),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5212597A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
