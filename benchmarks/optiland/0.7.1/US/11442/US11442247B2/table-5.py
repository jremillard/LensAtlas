"""Telephoto lens, 6 elements, 2.53 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 0.1083, 0.1363, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.01696, -0.2046, 0.1107, -0.8524, 0.0, 0.0, 0.0),
    5: (0.0, -0.01491, -0.605, 1.153, -0.9687, 0.0, 0.0, 0.0),
    6: (0.0, -0.1976, -0.6009, 1.007, -0.3531, 0.0, 0.0, 0.0),
    7: (0.0, -0.1825, 0.2348, -0.2527, 0.1751, 0.0, 0.0, 0.0),
    8: (0.0, 0.09946, 0.0689, -0.1368, 0.04217, 0.0, 0.0, 0.0),
    9: (0.0, 0.1967, -0.1028, -0.119, 0.1691, -0.09477, 0.02709, -0.003243),
    10: (0.0, -0.2968, 0.1787, -0.2732, 0.3046, -0.1844, 0.05846, -0.007777),
    11: (0.0, -0.06406, -0.1332, 0.1154, -0.03298, -0.007078, 0.005075, -0.0006568),
    12: (0.0, 0.01336, -0.05541, 0.06187, -0.02251, -0.002856, 0.002901, -0.0003949),
    13: (0.0, -0.2049, 0.07063, -0.01563, 0.001195, -0.0005811, 0.0002831, -3.848e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.0, 0.282, 1.5371),  # 1
    (3.038, 0.483, None),
    (INF, 0.0, None),
    (11.779, 0.598, 1.5371),
    (-1.513, 0.023, None),  # 5
    (19.043, 0.589, 1.5371),
    (-1.361, 0.029, None),
    (-12.105, 0.249, 1.6689),
    (2.781, 0.564, None),
    (1.798, 0.25, 1.5371),  # 10
    (1.862, 0.274, None),
    (33.41, 0.249, 1.6689),
    (2.041, 0.16, None),
    (INF, 0.21, 1.5187),
    (INF, 0.458, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11442247B2/table-5")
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
