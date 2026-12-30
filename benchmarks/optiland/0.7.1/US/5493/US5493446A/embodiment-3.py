"""Projection lens for a television tube, 108.5 mm, F/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1429.93  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.5, -6.7143e-07, -1.5121e-10, -6.8647e-14, 1.8e-17, 0.0),
    6: (0.0, 1.2314e-07, -8.0391e-11, 1.8875e-14, 8.0434e-18, 0.0),
    10: (-2.5, 7.3671e-07, 2.563e-10, -1.1477e-13, -1.4e-17, 0.0),
    11: (1.0, 1.2686e-06, 9.0796e-11, 7.3043e-14, -7.1685e-18, -1.93e-20),
    12: (0.05, -7.1739e-07, 9.0143e-10, -4.8903e-19, 1.5777e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (68.083, 16.0, 1.59142),  # 1
    (84.494, 5.5, None),
    (113.923, 6.5, 1.73432),
    (77.172, 10.5, None),
    (79.0, 8.0, 1.49416),  # 5
    (103.0, 35.3, None),
    (83.204, 32.0, 1.62286),
    (-68.099, 5.0, 1.7918),
    (-123.717, 12.9, None),
    (1617.389, 8.0, 1.49416),  # 10
    (5217.297, 42.0, None),
    (-45.715, 7.0, 1.538),
    (-54.5, 5.0, 1.43978),
    (INF, 10.3, 1.54036),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5493446A/embodiment-3")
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
