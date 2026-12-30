"""Projection lens for a television tube, 92.2 mm, F/1.07. Optiland 0.7.1.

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
DISTANCE = 1011.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.309e-07, -2.397e-10, 7.099e-15, 3.673e-18),
    10: (0.0, -1.819e-06, 1.167e-09, -2.795e-12, 1.352e-15),
    11: (0.0, -1.288e-06, 1.605e-09, -2.79e-12, 1.349e-15),
    12: (-1.0, 1.539e-06, -2.721e-09, 1.437e-12, -4.243e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (71.64, 18.31, 1.589),  # 1
    (197.89, 0.5, None),
    (91.11, 5.0, 1.49),
    (56.97, 14.89, None),
    (1033.96, 5.0, 1.717),  # 5
    (163.63, 9.09, None),
    (77.55, 31.0, 1.697),
    (-60.38, 4.0, 1.717),
    (-127.82, 20.51, None),
    (-157.39, 6.0, 1.49),  # 10
    (-98.17, 32.0, None),
    (-35.8, 4.0, 1.489),
    (-55.0, 4.7, 1.437),
    (INF, 10.3, 1.54),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4989961A/example-3")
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
