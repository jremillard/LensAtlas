"""Miniature camera lens, 6 elements, 3.92 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1.17, -0.000806, -5.53e-05, -1.82e-06, 6.86e-08, 0.0),
    4: (-0.03, 0.00216, -0.00139, 9.6e-06, -5.63e-05, 0.0),
    5: (-0.77, 0.000799, -0.00077, -5.14e-05, -2.74e-05, 0.0),
    6: (-4.92, -0.0011, 0.000318, -0.000466, 0.000284, 0.0),
    8: (2.97, -0.00751, -0.00128, -0.00139, 0.000315, 0.0),
    9: (0.74, -0.0354, 0.0217, -0.00833, 0.00145, 0.0),
    10: (4.66, -0.0247, 0.0249, -0.00974, 0.00218, -5.2e-05),
    11: (41.15, 0.0017, 0.00707, -0.00203, 0.000289, -1.16e-05),
    12: (-49.45, -0.0265, 2.12e-05, 0.000628, -7.78e-05, -5e-06),
    13: (-2.7, -0.032, 0.00503, -0.000656, 5.29e-05, -2.31e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.511, 0.726, 1.56),  # 1
    (5.233, 2.257, None),
    (9.176, 4.701, 1.65),
    (2.698, 0.996, None),
    (5.523, 2.632, 1.68),  # 5
    (-5.788, 0.095, None),
    (INF, 0.035, None),
    (4.108, 1.463, 1.54),
    (-3.456, 0.2, None),
    (-4.337, 1.509, 1.65),  # 10
    (19.968, 1.028, None),
    (6.545, 0.857, 1.54),
    (3.319, 0.681, None),
    (INF, 0.21, 1.52),
    (INF, 0.6, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009681B2/table-11")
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
