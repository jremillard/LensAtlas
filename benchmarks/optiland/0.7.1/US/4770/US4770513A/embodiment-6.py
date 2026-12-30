"""Projection lens for a television tube, 138 mm, F/1.16. Optiland 0.7.1.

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
DISTANCE = 4349.4  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.066e-07, -2.368e-11, 2.1e-15, -8.124e-19),
    10: (0.0, 3.883e-07, -1.374e-10, 8.384e-14, -1.449e-17),
    11: (-1.0, 1.188e-06, -2.196e-10, 1.082e-13, -2.688e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (132.347, 17.0, 1.51872),  # 1
    (1522.971, 0.8, None),
    (118.817, 17.4, 1.49311),
    (INF, 5.4, 1.58975),
    (129.631, 64.7, None),  # 5
    (119.22, 24.0, 1.62287),
    (-80.0, 4.5, 1.70444),
    (-148.507, 5.8, None),
    (125.766, 5.6, 1.49311),
    (98.443, 34.4, None),  # 10
    (-46.449, 6.0, 1.49311),
    (INF, 4.4, None),
    (INF, 16.0, 1.51872),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770513A/embodiment-6")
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
