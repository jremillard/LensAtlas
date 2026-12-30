"""Telephoto lens, 7 elements, 19.05 mm, f/3.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.63551, 0.00028, 1e-05, 0.0, 0.0),
    5: (0.0, 0.002, 2e-05, -2e-05, 0.0),
    6: (0.0, 0.00091, 0.0001, -3e-05, 0.0),
    7: (0.0, -0.00302, 3e-05, -1e-05, 0.0),
    8: (0.0, 6e-05, 0.0, -2e-05, 0.0),
    9: (0.0, -0.00266, 3e-05, -2e-05, 0.0),
    10: (0.0, -0.00643, -0.00033, 5e-05, 0.0),
    11: (0.0, -0.00319, -0.00017, 8e-05, -1e-05),
    12: (0.0, -0.00763, 0.00033, 5e-05, 0.0),
    13: (0.0, -0.00794, 0.00037, 3e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.0, 1.723),  # 1
    (INF, 4.0, 1.723),
    (INF, 2.35, None),
    (4.65, 2.277, 1.537),
    (-11.59, 0.129, None),  # 5
    (-10.71, 0.3, 1.621),
    (4.75, 0.815, None),
    (8.02, 1.466, 1.679),
    (51.79, 0.063, None),
    (5.63, 1.119, 1.621),  # 10
    (4.2, 2.809, None),
    (4.62, 0.506, 1.547),
    (4.65, 5.563, None),
    (INF, 0.21, 1.519),
    (INF, 3.034, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11852896B2/table-3")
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
