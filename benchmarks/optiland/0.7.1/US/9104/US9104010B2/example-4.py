"""Camera lens, 7 elements, 18.32 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    2: (2.13028, 9.86836e-05, 4.88682e-08, -9.74939e-08, 0.0, 0.0, 0.0, -1.1186e-10),
    13: (-2.63168, 0.000186803, 0.0, 3.76968e-06, 0.0, 1.35267e-07, 0.0, -1.07927e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (50.0, 0.8, 1.48749),  # 1
    (12.233, 2.72, None),
    (-24.379, 0.8, 1.62588),
    (77.306, 0.2, None),
    (16.097, 0.8, 1.80518),  # 5
    (9.256, 2.39, 1.883),
    (-37.72, 1.51, None),
    (INF, 1.0, None),
    (14.655, 2.44, 1.883),
    (-9.325, 0.8, 1.68893),  # 10
    (12.454, 1.59, None),
    (-13.674, 1.2, 1.8208),
    (-15.035, 13.084, None),
    (INF, 1.4, 1.5168),
    (INF, 0.500388, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9104010B2/example-4")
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
