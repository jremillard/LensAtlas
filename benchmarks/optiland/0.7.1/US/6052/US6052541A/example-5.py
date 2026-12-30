"""Viewfinder for a compact camera, 5 parts, magnification 0.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.004777, -0.0002266, 0.0),
    2: (0.0, 0.005356, -0.0004178, 0.0),
    4: (0.0, -0.0009205, 2.315e-05, 0.0),
    5: (0.0, 0.00203, -4.067e-05, 7.186e-06),
    10: (0.0, -9.653e-05, -9.117e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-14.74, 1.5, 1.4917),  # 1
    (7.037, 4.02, None),
    (INF, 4.0, None),
    (13.19, 3.5, 1.49171),
    (-4.309, 1.5, None),  # 5
    (INF, 14.0, 1.5709),
    (-18.0, 2.0, None),
    (INF, 25.0, 1.5709),
    (INF, 0.2, None),
    (27.63, 2.5, 1.49171),  # 10
    (-14.37, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6052541A/example-5")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f2_over_f1"] = None  # this program cannot calculate it
out["D_over_f1"] = None  # this program cannot calculate it
out["fe_over_R7"] = None  # this program cannot calculate it
print(json.dumps(out))
