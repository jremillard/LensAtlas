"""Projection television lens, 5 lenses, F/1, f = 86.48 mm. Optiland 0.7.1.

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
DISTANCE = 799.87  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.006, -2.352e-07, 1.149e-09, -8.983e-14, -9.505e-18),
    2: (0.0, 2.543e-06, 4.002e-10, 5.431e-14, -1.737e-18),
    3: (0.0, 3.547e-06, -1.991e-09, 1.792e-13, 9.17e-18),
    4: (0.0, 9.238e-07, -1.173e-09, 8.399e-14, 1.865e-17),
    7: (0.0, -6.403e-07, -5.174e-10, -4.612e-13, -2.548e-17),
    8: (0.0, -8.727e-08, -2.87e-10, -5.78e-13, 6.474e-17),
    9: (-1.0, 3.901e-07, -3.167e-09, 2.43e-12, -9.255e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (167.978, 8.201, 1.492),  # 1
    (-236.105, 7.454, None),
    (350.596, 4.025, 1.492),
    (115.044, 27.951, None),
    (73.137, 22.079, 1.519),  # 5
    (-167.444, 21.614, None),
    (649.393, 5.676, 1.492),
    (-289.08, 37.0, None),
    (-32.275, 4.0, 1.491),
    (-47.0, 5.0, 1.438),  # 10
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792217A/example-1")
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
