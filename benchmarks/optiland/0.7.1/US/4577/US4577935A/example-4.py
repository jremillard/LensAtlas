"""Projection television lens, 100 mm F/1.05, example 4. Optiland 0.7.1.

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
DISTANCE = 971.5341  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0033122, -1.448e-07, 7.6214e-11, -5.7497e-14, 4.6838e-18, 4.8343e-21, -8.0975e-25, -1.3712e-28),
    5: (0.0, 0.00017879, 3.9716e-08, 4.6853e-11, -1.94e-14, 9.8969e-19, 9.046e-21, 5.0557e-25, 2.6655e-29),
    6: (0.0, -0.012599, -3.5625e-06, 1.0372e-08, -1.3023e-11, 6.4752e-15, 2.4089e-19, -1.1402e-21, 2.2772e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (168.929, 17.6, 1.491),  # 1
    (INF, 59.2, None),
    (138.735, 17.9, 1.62),
    (-214.948, 2.0, 1.491),
    (-132.472, 38.7, None),  # 5
    (INF, 10.8, 1.491),
    (INF, 9.591834, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4577935A/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
