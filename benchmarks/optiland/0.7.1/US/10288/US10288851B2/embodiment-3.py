"""Infrared lens, 4 elements, 1.813 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.43772, 0.030634, -1.5479, 13.597, -67.572, 154.47, -130.8),
    4: (8.1615, -0.033884, 0.30336, -2.4443, 0.35695, -0.0075217, 2.2889),
    5: (4.3595, 0.035555, -3.6641, 13.055, -14.214, -8.0817, 17.803),
    6: (-0.77595, -0.14214, 2.4741, -5.8714, 7.4533, -2.097, 1.7837),
    7: (-0.22013, 1.0176, -2.7095, 25.084, -81.86, 115.95, -59.978),
    8: (-3.5291, 0.19415, -0.27637, 1.8891, -5.3143, 5.6695, -2.1332),
    9: (-45.011, -0.0024745, -0.31146, 0.35957, -0.13117, 0.0092867, 0.002012),
    10: (-6.9434, 0.045947, -0.39585, 0.52385, -0.38029, 0.14139, -0.020783),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.073, None),  # 1
    (INF, -0.073, None),
    (1.063, 0.459, 1.5275),
    (3.77, 0.289, None),
    (-1.947, 0.407, 1.6157),  # 5
    (-0.639, 0.032, None),
    (-0.707, 0.307, 1.5275),
    (-1.004, 0.031, None),
    (1.111, 0.335, 1.5275),
    (0.56, 0.678, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10288851B2/embodiment-3")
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
