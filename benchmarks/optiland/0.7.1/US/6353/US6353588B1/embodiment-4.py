"""Optical disc lens, 2 elements, 2.8283 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.413  # um
STOP = 1  # not given in the patent
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 0.002361717, 5.220805e-05, -7.402689e-07, -2.438281e-07),
    2: (-1.0, 0.00360441, -0.0004572956, 3.47361e-05, -1.328485e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.0065, 2.23, 1.603351),  # 1
    (-20.3309, 0.25, None),
    (1.1285, 1.03, 1.527118),
    (0.8996, 0.52, None),
    (INF, 0.1, 1.537978),  # 5
    (INF, 0.280287, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353588B1/embodiment-4")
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
out["bf_lens"] = None  # this program cannot calculate it
print(json.dumps(out))
