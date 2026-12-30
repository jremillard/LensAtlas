"""Miniature camera lens, 3 elements, 4.95 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.68903, 0.0161, 0.00147, 0.00191, -0.00101, 0.0, 0.0, 0.0, 0.0),
    2: (25.40905, -0.0107, -0.0274, 0.0124, -0.011, 0.0, 0.0, 0.0, 0.0),
    4: (-1.49646, -0.00521, -0.217, 0.384, -0.347, 0.123, 2.27e-09, 3.23e-10, 3.8e-11),
    5: (0.853229, -0.0435, 0.0461, -0.00749, 0.00309, 0.0, 0.0, 0.0, 0.0),
    6: (-36.386, -0.0226, 0.00611, -0.000614, 2.18e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-149773.5, -0.017, -0.00086, 0.000279, -1.26e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.89474, 0.963884, 1.58313),  # 1
    (5.83313, 0.273431, None),
    (INF, 0.798057, None),
    (-1.17555, 0.74489, 1.82114),
    (-2.15009, 0.1, None),  # 5
    (3.38558, 1.517494, 1.6935),
    (325.838, 2.030844, None),
    (INF, 0.3, 1.56883),
    (INF, 0.0171753, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7423817B2/embodiment-1")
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
