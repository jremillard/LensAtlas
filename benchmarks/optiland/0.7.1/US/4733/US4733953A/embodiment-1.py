"""Projection television lens, 4 lenses, F/1, f = 130.32 mm. Optiland 0.7.1.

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
DISTANCE = 2050.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.298371, -1.13396e-07, -5.18819e-12, -3.11515e-15, -5.31172e-19),
    2: (0.0, 7.61591e-08, -1.19864e-11, -1.70684e-15, 1.99136e-19),
    7: (-0.609498, -3.65481e-06, 1.52899e-09, -4.3474e-14, -5.57238e-17),
    8: (0.0, -2.26468e-06, 6.93637e-10, -5.96819e-14, -2.25483e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (92.508, 30.0, 1.49294),  # 1
    (-416.197, 23.39, None),
    (-773.49, 4.0, 1.81264),
    (420.502, 38.11, None),
    (146.358, 23.0, 1.68081),  # 5
    (-172.647, 42.44, None),
    (-56.576, 4.0, 1.49294),
    (332.193, 11.3, None),
    (INF, 11.3, 1.50701),
    (-2350.0, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4733953A/embodiment-1")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
