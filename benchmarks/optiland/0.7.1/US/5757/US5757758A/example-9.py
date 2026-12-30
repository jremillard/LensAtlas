"""Optical disc lens or collimator, 3 elements, 3.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 635.0  # um
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.000308265, -0.00193069, 0.00412143, -0.00229694, 0.0, 0.000251949, 0.0, -1.58482e-05),
    3: (-0.83962, 0.0, 0.0044559, 0.0, 0.0002384, 0.0, 6.6596e-06, 0.0, -7.7995e-06),
    4: (-17.696, 0.0, 0.009968, 0.0, -0.0044437, 0.0, 0.00092652, 0.0, -8.1284e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.49005),  # 1
    (INF, 1.0, None),
    (2.062, 2.6, 1.49005),
    (-5.078, 1.61, None),
    (INF, 0.6, 1.58),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757758A/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
