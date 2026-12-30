"""Miniature camera lens, 7 elements, 3.166 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0023483, 1.8531e-05, 0.0, 0.0),
    2: (0.0, -0.0027242, -0.00046246, 0.0, 0.0),
    3: (0.0, 0.0015923, 0.0013811, 0.0, 0.0),
    4: (0.0, 0.0023964, 0.00052067, 0.0, 0.0),
    8: (0.0, 0.0020679, 0.00015744, 5.2633e-05, -2.5139e-05),
    9: (0.0, -0.0055756, -0.00048888, 0.00036114, -3.894e-05),
    10: (0.0, -0.012112, 0.00031724, 0.00069229, -6.3864e-05),
    11: (0.0, -0.013503, 0.0030251, -0.00055277, 6.6208e-05),
    12: (0.0, -0.0010109, 0.00050109, -0.00017585, 1.4231e-05),
    13: (0.0, 0.0077453, 0.001058, 5.5385e-05, -4.7434e-06),
    14: (0.0, -0.031178, 0.00081158, -4.3599e-05, 1.5809e-05),
    15: (0.0, -0.040082, 0.0018155, -7.9485e-05, -2.3984e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.098, 0.55, 1.592),  # 1
    (2.064, 1.787, None),
    (-2.514, 0.979, 1.6612),
    (-3.35, 0.228, None),
    (INF, -0.128, None),  # 5
    (8.613, 1.4, 1.755),
    (-6.028, 0.851, None),
    (7.76, 1.289, 1.5365),
    (-7.041, 0.228, None),
    (-4.861, 0.539, 1.6612),  # 10
    (6.197, 0.128, None),
    (6.833, 1.553, 1.5365),
    (-3.273, 0.1, None),
    (4.207, 0.797, 1.5365),
    (3.166, 1.0, None),  # 15
    (INF, 0.4, 1.5168),
    (INF, 0.889, None),
    (INF, 0.4, 1.5168),
    (INF, 0.011, None),
    (INF, 0.001916, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12164083B2/table-13")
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
