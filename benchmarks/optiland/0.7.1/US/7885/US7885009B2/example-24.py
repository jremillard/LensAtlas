"""Projection lens, 8 elements, 6.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.7986, 0.013729, -0.0026533, -1.7033e-05, 5.1555e-05, 1.8965e-06, -8.4746e-07, -8.9919e-08, 2.8009e-09, 2.4766e-09, 3.2774e-10, 1.7242e-11, -1.773e-11, 9.3789e-13),
    2: (45612.0, 0.015484, -0.0036993, 0.0010665, -0.00015997, -1.6658e-05, 5.2724e-06, 9.7924e-07, -7.6163e-09, -2.607e-08, -1.0043e-10, 1.8972e-09, 6.6535e-10, -4.811e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.206, 1.6, 1.491),  # 1
    (-854.287, 2.5, None),
    (14.407, 2.0, 1.8467),
    (-26.255, 0.06, None),
    (-61.492, 0.8, 1.834),  # 5
    (4.34, 0.2, None),
    (6.109, 1.8, 1.575),
    (-54.407, 0.5, None),
    (-6.609, 4.0, 1.834),
    (-5.485, 2.2, None),  # 10
    (479.799, 0.8, 1.8467),
    (9.706, 3.0, 1.497),
    (-12.037, 0.1, None),
    (10.428, 3.2, 1.4875),
    (-40.991, 3.14, None),  # 15
    (INF, 8.6, 1.9037),
    (INF, 2.1, 1.5163),
    (INF, -0.004318938, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-24")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
