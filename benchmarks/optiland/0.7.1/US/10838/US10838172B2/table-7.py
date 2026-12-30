"""Miniature camera lens, 5 elements, 5.605 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.00385, -0.00148, 0.0132, -0.0139, 0.00949, 0.0, 0.0),
    2: (-1380.0, 0.049, -0.0176, 0.0428, -0.0104, 0.0, 0.0, 0.0),
    3: (88.8, 0.0217, 0.0267, 0.00309, 0.000665, 0.00266, 0.00239, 0.0),
    4: (2.2, 0.0464, 0.0252, 0.137, -0.3, 0.35, 0.0, 0.0),
    5: (-2.11e+16, -0.164, 0.00305, -0.0251, 0.0541, -0.0382, 0.0, 0.0),
    6: (-5.57, -0.155, 0.0243, 0.00613, 0.00315, -0.00162, 0.0, 0.0),
    7: (-881.0, -0.0628, -0.0305, 0.0169, -0.00264, 0.000176, -2.24e-05, 0.0),
    8: (-11.1, -0.0291, 0.00173, -0.00096, 0.000133, 1.21e-05, -3.63e-06, 0.0),
    9: (-894.0, -0.0771, 0.0623, -0.0285, 0.00754, -0.00115, 9.52e-05, -3.39e-06),
    10: (-1.29e+26, -0.131, 0.0762, -0.0235, 0.00393, -0.000325, 1.02e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.391, 0.723, 1.534),  # 1
    (17.491, 0.03, None),
    (16.288, 0.319, 1.658),
    (2.979, 1.003, None),
    (170.801, 0.328, 1.547),  # 5
    (6.143, 0.544, None),
    (17.822, 1.152, 1.547),
    (3.463, 0.173, None),
    (14.397, 0.61, 1.642),
    (-93.616, 0.03, None),  # 10
    (INF, 0.11, 1.517),
    (INF, 0.48, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838172B2/table-7")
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
