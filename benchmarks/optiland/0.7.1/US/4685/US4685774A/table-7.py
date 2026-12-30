"""Projection lens for a television tube, 78.27 mm, F/1. Optiland 0.7.1.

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
    1: (0.0, -5.394e-07, -7.509e-10, 2.98e-13, 2.197e-17, -9.188e-20, -5.645e-23),
    2: (0.0, 5.062e-07, -1.028e-10, 2.579e-13, 2.388e-16, -6.914e-20, -4.258e-23),
    3: (-1.0, -4.653e-07, 7.778e-11, 5.899e-14, 3.768e-18, -2.063e-21, 1.237e-24),
    4: (-1.0, -3.364e-07, -1.158e-10, -5.415e-14, 9.965e-18, 1.264e-20, -6.475e-26),
    5: (0.01, 1.58e-06, -1.122e-09, -8.019e-13, 5.435e-16, 5.326e-19, -4.744e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.859, 8.0, 1.491),  # 1
    (126.597, 20.019, None),
    (104.999, 29.0, 1.491),
    (-62.298, 40.731, None),
    (-38.32, 5.0, 1.586),  # 5
    (-44.605, 3.0, None),
    (-42.0, 6.0, 1.526),
    (-48.0, 7.0, 1.46),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4685774A/table-7")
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
