"""Projection lens, 5 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.22226, -0.013203, -0.93862, 2.0421, -0.05684, -3.3998, 3.5449, -1.2434, 0.029779, 0.015104, 0.0065914, 0.0064596),
    2: (-1.0, -0.2113, -0.15646, -0.033501, -0.60628, 1.9923, 1.7944, -7.6092, 5.2388, -0.29865, -0.1231, -0.0448, -0.18071),
    10: (0.0, 0.0, -0.031744, -0.033533, 0.067395, -0.03003, -0.033001, -0.0012139, 0.0083765, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.017404, 0.072987, -0.094489, 0.0055023, 0.032717, -0.0023563, -0.021275, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.342, 0.15, 1.491),  # 1
    (0.551, 1.22, None),
    (4.755, 0.3, 1.8),
    (-3.326, 0.6, None),
    (INF, 1.79, None),  # 5
    (-2.655, 0.06, 1.8052),
    (2.431, 0.03, None),
    (3.284, 0.44, 1.7395),
    (-2.04, 0.01, None),
    (1.774, 0.63, 1.49),  # 10
    (-1.909, 0.59, None),
    (INF, 1.54, 1.5163),
    (INF, -0.008503838, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8441736B2/comparative-example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
