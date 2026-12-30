"""Miniature camera lens, 4 elements, 5.14 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (4.2272, -0.00084154, 0.033644, -0.016878, 0.0071535),
    5: (-1.5523, 0.022157, -0.011749, 0.0037361, 0.0),
    6: (-19420.0, 0.083063, -0.032821, 0.0079071, -0.0009484),
    7: (-11.829, -0.02858, 0.026824, -0.0046918, 0.00011729),
    8: (-2.8662, -0.034945, 0.0064171, -0.00038843, 0.0),
    9: (-3.1664, -0.030308, 0.0037325, -0.00016144, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.7108, 1.0603, 1.58313),
    (-8.342, 0.2982, None),
    (-3.2482, 0.6, 1.57268),
    (4.6789, 0.2875, None),  # 5
    (-38.8125, 1.0811, 1.50913),
    (-2.8236, 0.11, None),
    (1.8103, 0.8, 1.50913),
    (1.5676, 1.6, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.5119, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-2")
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
