"""Dot projector lens, 3 lenses, 3.45 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-96.9561, 0.54916, -0.87336, 2.861, -2.8827, -1.6627, 15.437, -15.632),
    2: (-2.0033, 0.67383, -4.4333, 17.415, -45.964, 90.242, -112.29, 86.482),
    3: (4.2615, 0.14161, -9.0635, 48.773, -149.07, 259.89, -127.98, -185.23),
    4: (-0.2657, -0.58094, -1.2946, 21.553, -96.196, 248.07, -346.95, 194.69),
    5: (50.0, -0.02588, -0.02585, 0.058756, -0.08237, 0.080436, -0.04194, 0.008678),
    6: (-0.2314, 0.001394, -0.00436, 0.003095, -0.00298, 0.000728, 0.000175, -5.2e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-12.4476, 0.4746, 1.74),  # 1
    (-1.2122, 0.1445, None),
    (-1.754, 0.3, 1.53),
    (0.9689, 1.066, None),
    (-16.2639, 0.9649, 1.53),  # 5
    (-1.2465, 0.05, None),
    (INF, 0.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11137573B2/example-4")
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
