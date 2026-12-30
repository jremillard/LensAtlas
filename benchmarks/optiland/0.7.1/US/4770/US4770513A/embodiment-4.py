"""Projection lens for a television tube, 143.8 mm, F/1.2. Optiland 0.7.1.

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
DISTANCE = 1722.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.227e-08, -1.847e-12, -1.525e-15, 8.643e-20),
    10: (0.0, 5.352e-07, -3.344e-10, 2.95e-13, -6.651e-17),
    11: (-1.0, 1.401e-07, -3.942e-10, 1.706e-13, -9.423e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (120.7, 16.25, 1.49311),  # 1
    (2215.984, 0.96, None),
    (144.213, 20.08, 1.62287),
    (-400.0, 5.74, 1.6241),
    (108.3, 70.6, None),  # 5
    (125.539, 20.1, 1.62287),
    (-93.688, 5.7, 1.6241),
    (-237.072, 17.2, None),
    (168.004, 8.1, 1.49311),
    (114.702, 40.2, None),  # 10
    (-70.222, 6.7, 1.49311),
    (INF, 0.0, None),
    (INF, 10.8, 1.41),
    (INF, 9.7, 1.51872),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770513A/embodiment-4")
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
