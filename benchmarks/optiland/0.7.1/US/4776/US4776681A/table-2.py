"""Projection lens for a television tube, 98 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.415e-07, -3.459e-10, -1.754e-14, 9.931e-18, 2.677e-21, 8.838e-26),
    2: (0.0, -6.444e-07, -2.767e-10, -1.466e-14, 2.113e-17, 1.639e-21, -3.375e-25),
    5: (0.0, -6.034e-07, -5.18e-10, -1.675e-13, 1.545e-16, 4.823e-20, -2.839e-23),
    6: (0.0, -1.786e-08, -3.985e-10, -8.618e-14, 7.902e-17, 4.447e-20, -1.152e-23),
    7: (-0.2, -8.718e-07, 5.821e-10, -9.587e-14, -7.466e-17, 8.381e-22, 2.365e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (101.387, 12.64, 1.492),  # 1
    (176.364, 35.27, None),
    (92.755, 23.6, 1.589),
    (-182.539, 30.11, None),
    (669.24, 10.6, 1.492),  # 5
    (1279.583, 33.232, None),
    (-46.976, 6.0, 1.492),
    (-72.0, 5.0, 1.439),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4776681A/table-2")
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
