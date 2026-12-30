"""Binocular magnifier for a small bright screen, 5 elements, f 32 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.0350869e-06, -1.3712518e-08, 2.2478209e-11, -1.1904954e-14),
    8: (-1.0, 1.5410828e-07, -7.7980634e-10, -8.2352009e-13, 6.8468427e-16),
    10: (-1.0, -5.6828165e-10, 1.6465498e-09, -9.6092972e-13, 9.2018506e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-40.4, 6.8, 1.80518),  # 1
    (-26.8, 0.1, None),
    (494.0, 6.2, 1.713),
    (-191.1, 0.1, None),
    (93.7, 7.9, 1.713),  # 5
    (-755.3, 10.7, None),
    (-154.0, 12.4, 1.713),
    (-47.6, 4.8, None),
    (-137.2, 8.1, 1.713),
    (-52.3, 40.0, None),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3936152A/example-1")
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
print(json.dumps(out))
