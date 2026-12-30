"""Telephoto lens, 6 elements, 2.66 mm, f/2.2. Optiland 0.7.1.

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
    2: (0.0, 0.1272, 0.1085, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.05752, -0.2163, 0.1711, -0.7241, 0.0, 0.0, 0.0),
    5: (0.0, -0.05608, -0.5231, 1.099, -0.9814, 0.0, 0.0, 0.0),
    6: (0.0, -0.2803, -0.5734, 1.114, -0.405, 0.0, 0.0, 0.0),
    7: (0.0, -0.1824, 0.2425, -0.283, 0.2515, 0.0, 0.0, 0.0),
    8: (0.0, 0.1537, 0.03826, -0.157, 0.05545, 0.0, 0.0, 0.0),
    9: (0.0, 0.2463, -0.1849, -0.07733, 0.16, -0.09253, 0.02587, -0.003029),
    10: (0.0, -0.2396, 0.1424, -0.2598, 0.3013, -0.1833, 0.05917, -0.008148),
    11: (0.0, -0.0171, -0.1611, 0.123, -0.03237, -0.007528, 0.005101, -0.0006493),
    12: (0.0, -0.002771, -0.05158, 0.06045, -0.02197, -0.002753, 0.002858, -0.0003947),
    13: (0.0, -0.2035, 0.06654, -0.01453, 0.001114, -0.0005971, 0.0002974, -3.965e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.0, 0.295, 1.5371),  # 1
    (4.007, 0.462, None),
    (INF, 0.0, None),
    (10.906, 0.564, 1.5371),
    (-1.851, 0.027, None),  # 5
    (6.504, 0.554, 1.5371),
    (-1.405, 0.029, None),
    (-16.734, 0.25, 1.6689),
    (2.5, 0.604, None),
    (2.163, 0.25, 1.5371),  # 10
    (2.143, 0.282, None),
    (19.465, 0.25, 1.6689),
    (2.059, 0.16, None),
    (INF, 0.21, 1.5187),
    (INF, 0.467, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11442247B2/table-3")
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
