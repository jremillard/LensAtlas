"""Projection television lens, 8 lenses, F/1.2, f = 136.04 mm. Optiland 0.7.1.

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
DISTANCE = 1042.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -7.81559e-07, 7.0223e-12, -4.5705e-15, -1.52311e-18),
    12: (0.0, -2.62554e-07, 1.07062e-10, 3.82736e-14, -2.92188e-18),
    13: (-0.271719, 3.24894e-07, -2.84276e-11, 7.41442e-14, -2.9058e-17),
    14: (1.31856, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (222.41, 13.0, 1.69686),  # 1
    (-1164.46, 1.0, None),
    (75.059, 15.3, 1.69686),
    (170.733, 8.0, None),
    (1943.904, 4.5, 1.7049),  # 5
    (66.589, 47.55, None),
    (98.372, 27.0, 1.59161),
    (-142.271, 8.25, None),
    (-145.689, 3.5, 1.62443),
    (-386.033, 35.0, None),  # 10
    (-7268.357, 7.0, 1.49425),
    (-130.565, 21.05, None),
    (-67.941, 3.5, 1.49425),
    (-91.631, 10.0, None),
    (-88.576, 3.0, 1.62443),  # 15
    (INF, 20.8, 1.41),
    (INF, 7.0, 1.5423),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015076A/example-6")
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
