"""Infrared lens, 4 elements, 2.51 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.9509, 0.047657, 0.044791, -0.31528, 0.92014, -1.3879, 0.70026),
    3: (-52.504, 0.11408, -0.41206, 1.3008, -3.2604, 2.8459, 0.059787),
    5: (-125.44, -0.23122, -0.17162, 0.057875, -1.6347, 3.13, -3.8885),
    6: (-4.8591, -0.17096, 0.0536, -0.45947, 0.76499, -0.7359, 0.28817),
    7: (0.43595, 0.037854, -0.085938, -0.10363, 0.5887, -0.47059, 0.11763),
    8: (-1.0344, 0.18177, -0.26281, 0.13545, -0.0051831, 0.010104, -0.0070154),
    9: (-13.202, 0.041167, -0.21205, 0.21059, -0.10511, 0.025769, -0.002463),
    10: (-4.2385, -0.080619, 0.012802, 0.0082684, -0.0057591, 0.0012536, -9.4439e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (1.763, 0.401, 1.6127),
    (3.831, 0.076, None),
    (INF, 0.414, None),
    (-12.829, 0.428, 1.6127),  # 5
    (-5.613, 0.264, None),
    (-1.548, 0.738, 1.6127),
    (-0.801, 0.032, None),
    (1.483, 0.443, 1.6127),
    (0.717, 0.64, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.4, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564393B2/embodiment-3")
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
