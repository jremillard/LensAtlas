"""Projection lens, 4 elements, 7.8 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00025869, -3.2104e-06, 1.4273e-08, -2.7853e-08),
    8: (0.0, 0.00033175, -1.2454e-06, 2.2629e-07, -2.5652e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.477, 1.93, 1.8467),  # 1
    (-9.687, 1.43, None),
    (INF, 2.47, None),
    (-3.001, 0.61, 1.8052),
    (26.588, 2.68, 1.804),  # 5
    (-5.179, 0.11, None),
    (103.568, 2.51, 1.6935),
    (-6.977, 3.19, None),
    (INF, 9.0, 1.7725),
    (INF, 2.1, 1.5163),  # 10
    (INF, -0.01003715, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-6")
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
