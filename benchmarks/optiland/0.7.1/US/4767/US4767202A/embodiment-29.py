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
DISTANCE = 2.66  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.96438, 0.60626, 0.11403, 1.7038, 1.1046),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.2, 1.51078),  # 1
    (INF, 1.0, None),
    (0.987, 0.75, 1.51078),
    (-437.002, 0.006, 1.51539),
    (-437.002, 0.335, None),  # 5
    (1.457, 0.387, 1.76492),
    (-1.615, 0.466, None),
    (INF, 0.24, 1.57147),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767202A/embodiment-29")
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
