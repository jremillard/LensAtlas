"""Projection lens for a television tube, 78.48 mm, F/1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.568e-07, -6.422e-10, 2.063e-13, -1.799e-17, -1.073e-19, -5.473e-23),
    2: (0.0, 7.056e-07, -6.771e-11, 1.784e-13, 1.469e-16, -1.012e-19, -3.577e-23),
    3: (-1.0, -4.168e-07, 8.955e-11, 5.212e-14, 5.07e-18, -2.303e-21, 3.823e-24),
    4: (-1.0, -2.98e-07, -8.18e-11, -6.413e-14, 1.105e-17, 1.728e-20, -3.84e-26),
    5: (0.01, -2.465e-06, 1.867e-09, -1.066e-12, 2.506e-15, -3.208e-18, 1.547e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.083, 7.0, 1.491),  # 1
    (124.029, 22.605, None),
    (102.219, 27.0, 1.491),
    (-64.593, 42.779, None),
    (-38.637, 2.0, 1.491),  # 5
    (INF, 6.961489, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4685774A/table-2")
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
