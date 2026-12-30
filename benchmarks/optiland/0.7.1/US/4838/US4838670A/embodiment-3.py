"""Projection television lens, 5 lenses, F/1, f = 90 mm. Optiland 0.7.1.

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
DISTANCE = 836.94  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.34892, -1.02937e-06, -3.81837e-10, -1.37352e-13, 0.0),
    2: (0.0, -3.92904e-07, -5.45776e-11, -1.07311e-13, 0.0),
    3: (0.0, 8.07718e-08, 2.23693e-10, -2.53365e-14, 0.0),
    8: (0.0, -1.59851e-08, -1.46401e-10, 4.9807e-14, 0.0),
    9: (-3.74612, -5.95154e-06, 1.5091e-09, -5.12277e-13, -4.25745e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (99.992, 16.0, 1.49425),  # 1
    (-167.517, 17.14, None),
    (-135.098, 3.5, 1.62444),
    (80.274, 4.23, None),
    (92.884, 30.0, 1.64275),  # 5
    (-114.641, 1.0, None),
    (147.04, 15.0, 1.49425),
    (-159.356, 46.26, None),
    (-43.585, 3.5, 1.49425),
    (INF, 13.0, 1.4119),  # 10
    (INF, 11.5, 1.5423),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838670A/embodiment-3")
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
