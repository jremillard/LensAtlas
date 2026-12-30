"""Miniature camera lens, 4 elements, 2.16 mm, f/1.949. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (3.3235, -0.11808, -2.4193, 28.171, -205.09, 812.7, -1672.8, 1389.8),
    2: (-20.072, -0.78722, 1.0437, -1.9622, 0.24976, 13.073, -36.687, 31.718),
    3: (-20.564, -1.1642, 1.4959, -4.7477, 28.27, -75.449, 94.041, -45.229),
    4: (0.13547, -0.61466, 0.44555, -0.52467, 1.9246, -4.3344, 4.8001, -2.0761),
    5: (-7.3953, 0.43163, -0.9083, 1.144, -1.9103, 2.8074, -1.5404, 0.064618),
    6: (-0.90115, 0.59155, 0.31361, -4.9515, 15.225, -23.365, 18.395, -5.7556),
    7: (-17.888, -0.1705, -0.16758, -0.095144, 0.82376, -1.2452, 0.82896, -0.20584),
    8: (-3.8547, -0.30207, 0.30165, -0.29273, 0.20774, -0.097578, 0.026351, -0.003073),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.366, 0.512, 1.5439),  # 1
    (-3.7, 0.172, None),
    (5.259, 0.306, 1.64),
    (1.694, 0.166, None),
    (-6.599, 0.681, 1.5439),  # 5
    (-0.681, 0.06, None),
    (1.026, 0.3, 1.5439),
    (0.446, 0.498, None),
    (INF, 0.11, 1.5168),
    (INF, 0.409, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11586014B2/embodiment-3")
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
