"""Optical disc lens, two lenses with one asphere, NA 0.47, laser at a finite distance. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.8  # um
STOP = 3  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 2.781  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.12854, -0.0020694, -0.028258, 0.0030658),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.2, 1.51078),  # 1
    (INF, 1.0, None),
    (1.532, 0.372, 1.78458),
    (-3.025, 0.718, None),
    (1.399, 0.236, 1.78458),  # 5
    (-3.36, 0.31, None),
    (INF, 0.24, 1.57147),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767202A/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["cover_image"] = None  # this program cannot calculate it
print(json.dumps(out))
