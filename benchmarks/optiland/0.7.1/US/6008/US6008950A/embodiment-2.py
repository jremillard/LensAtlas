"""Projection lens for a television tube, 163 mm, F/1.1, two distances. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d10, d12
    1: (2605.95, 18.0, 59.94),
    2: (1850.27, 19.13, 63.04),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 8.26587e-06, -5.41648e-07, 7.57695e-09, -6.14213e-11, -7.52283e-13, 7.31778e-15, 0.0, -9.33172e-20),
    2: (0.0, -2.17241e-06, -5.81958e-08, 2.82413e-11, -1.47632e-11, -3.44057e-13, 2.81976e-15, 0.0, 6.85815e-21),
    11: (0.0, -1.33623e-05, 4.4585e-07, -2.35749e-09, -6.83115e-11, -5.16823e-12, 1.73515e-13, 0.0, -1.12704e-17),
    12: (0.0, 1.24308e-05, -6.30842e-07, 2.68811e-08, -5.37823e-10, 5.31444e-12, 9.38806e-15, 0.0, 6.51266e-18),
    13: (0.0, 0.0, 1.28842e-07, 0.0, 1.47744e-10, 0.0, -4.06661e-14, 0.0, 5.70312e-18),
}  # fmt: skip


def rows(d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (195.104, 19.9, 1.49178),  # 1
        (616.938, 45.6, None),
        (-959.556, 8.0, 1.7552),
        (158.213, 5.7, None),
        (202.056, 31.0, 1.7),  # 5
        (-278.281, 1.0, None),
        (151.729, 31.0, 1.7),
        (-341.064, 20.0, None),
        (-3303.685, 7.0, 1.7552),
        (177.84, d10, None),  # 10
        (-786.972, 14.0, 1.49178),
        (-149.95, d12, None),
        (-78.399, 6.0, 1.49178),
        (-120.0, 12.0, 1.435),
        (INF, 10.3, 1.5404),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008950A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
