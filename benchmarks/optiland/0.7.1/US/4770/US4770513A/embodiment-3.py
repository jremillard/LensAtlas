"""Projection lens for a television tube, 152.5 mm, F/1.03. Optiland 0.7.1.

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
DISTANCE = 1425.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.04e-08, -7.559e-12, 1.262e-15, -9.822e-20),
    6: (0.0, 1.683e-07, 6.758e-11, -2.936e-14, 8.893e-18),
    7: (-1.0, -8.489e-07, 1.625e-10, -6.551e-15, -8.379e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (174.189, 20.0, 1.49397),  # 1
    (-52099.519, 134.0, None),
    (111.11, 33.0, 1.62041),
    (-639.783, 12.3, None),
    (102.602, 9.0, 1.49397),  # 5
    (89.16, 50.4, None),
    (-74.937, 7.4, 1.49397),
    (INF, 0.0, None),
    (INF, 12.0, 1.41),
    (INF, 7.0, 1.51953),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770513A/embodiment-3")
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
