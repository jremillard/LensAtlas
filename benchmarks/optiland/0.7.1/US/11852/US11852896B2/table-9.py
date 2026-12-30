"""Telephoto lens, 7 elements, 19.0095 mm, f/3.16. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.68631, 0.00026, -1e-05, 0.0, 0.0, 0.0),
    5: (-2.34166, 0.00075, -2e-05, 0.0, 0.0, 0.0),
    6: (-99.0, -0.00146, 0.00012, 0.0, 0.0, 0.0),
    7: (0.0721, -0.00325, 3e-05, -1e-05, 0.0, 0.0),
    8: (0.06836, -0.00275, 0.00019, -1e-05, 0.0, 0.0),
    9: (-4.00987, -0.00302, 0.0003, -2e-05, 0.0, 0.0),
    10: (3.54991, -0.00262, -5e-05, 4e-05, -1e-05, 0.0),
    11: (-0.09767, -0.00599, 0.00033, 0.0001, 2e-05, -1e-05),
    12: (-0.62797, -0.00531, 0.00017, 6e-05, 1e-05, 0.0),
    13: (-21.9438, -0.00383, -0.0001, 2e-05, 1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 5.5, 1.723),  # 1
    (INF, 5.5, 1.723),
    (INF, 3.0, None),
    (5.07, 2.2, 1.537),
    (-12.96, 0.065, None),  # 5
    (359.79, 1.151, 1.621),
    (3.92, 1.4, None),
    (4.6, 1.2, 1.679),
    (14.16, 0.111, None),
    (11.34, 0.5, 1.621),  # 10
    (3.07, 1.5, None),
    (6.98, 0.899, 1.547),
    (30.81, 8.459, None),
    (INF, 0.21, 1.519),
    (INF, 0.762, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11852896B2/table-9")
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
