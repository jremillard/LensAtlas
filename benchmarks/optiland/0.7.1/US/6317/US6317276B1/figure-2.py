"""Lens system of an optical disc player, collimator 22 mm and objective 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.29  # no value depends on it
DISTANCE = 27.7849  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0, 0.00016476267, -3.6851582e-06, -1.6673246e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 0.00054654947, -1.8450681e-05, -1.1894212e-06, 0.0, 0.0, 0.0, 0.0),
    5: (-1.0, 0.0053402346, 0.00096736058, -0.00070966426, 0.00053389531, -0.00020281129, 3.6004705e-05, -2.4642647e-06),
    6: (-1.0, 0.016022656, 0.014144176, -0.016953307, 0.0069994014, -0.0010576552, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.7932378, 2.0, 1.489314),  # 1
    (-10.746879, 1.1, None),
    (INF, 1.6, 1.77666),
    (7.7580723, 5.0, None),
    (2.0146033, 2.926, 1.48851),  # 5
    (-4.2502398, 1.35, None),
    (INF, 0.6, 1.58057),
    (INF, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317276B1/figure-2")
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
print(json.dumps(out))
