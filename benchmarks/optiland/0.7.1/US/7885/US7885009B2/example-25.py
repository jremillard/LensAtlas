"""Projection lens, 8 elements, 6 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    3: (-1.0, 0.011694, -0.00076083, -0.00037624, -2.5041e-05, 3.1362e-05, 4.9472e-06, -9.7992e-07, -4.8235e-07, -3.5286e-08, 2.5192e-08, 7.9011e-09, -1.5843e-09),
    4: (-1.0, 0.011261, -9.1131e-05, -0.00056267, 5.0774e-06, 2.2289e-05, 5.2798e-06, -1.1635e-06, -7.1628e-07, -1.72e-08, 6.0047e-08, 1.7823e-08, -5.3066e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.705, 0.8, 1.74),  # 1
    (4.353, 1.283, None),
    (24.46, 0.8, 1.491),
    (9.115, 2.066, None),
    (25.576, 7.467, 1.7618),  # 5
    (-9.353, 4.271, None),
    (92.133, 0.8, 1.8348),
    (8.567, 2.0, None),
    (17.311, 3.0, 1.4875),
    (-7.889, 1.45, None),  # 10
    (48.501, 0.8, 1.8467),
    (9.976, 3.0, 1.497),
    (-18.39, 0.1, None),
    (16.077, 2.0, 1.4875),
    (-54.42, 2.5, None),  # 15
    (INF, 11.5, 1.9037),
    (INF, 2.1, 1.5163),
    (INF, 0.199, None),
    (INF, -0.001513542, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-25")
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
